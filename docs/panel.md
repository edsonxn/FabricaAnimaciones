# Panel de avance y vista previa

_Extraído de CLAUDE.md (1-oct-2026). Se lee solo cuando el video lo necesita._

## Panel de avance
`python fab.py panel [--puerto 8765] [--abrir] [--lienzo]` → http://127.0.0.1:8765 (clásico) · http://127.0.0.1:8765/v2 (lienzo, ver abajo). Muestra en vivo las 14 etapas de cada
proyecto de `videos/` (los nuevos aparecen solos; deduce el estado de los archivos y de los procesos en marcha),
disco libre, GPU y logs. **Avisos por voz**: un vigilante detecta etapas terminadas, hitos del render (25/50/75 %),
etapas que piden atención o se detienen, y un locutor los dice por las bocinas de la PC con **ElevenLabs** (desde el
27-oct-2026, el usuario: «para no gastar CPU ni GPU siempre ElevenLabs»; `nucleo/avisos.py` → `avisar.eleven`, voz
Alberto Rodríguez, caché por texto; respaldo: voz de Windows). Chatterbox (`avisos_voz.py`, Faraon) solo con
`"motor": "chatterbox"` en `panel_config.json`. Se controla desde el panel (activar/silencio, destino, probar) y `panel_config.json`. Lee archivos y procesos; lo único que lanza es la **vista previa**. Código en `nucleo/panel.py` + `nucleo/panel.html`.
**Render parcial (12-oct-2026)**: `python fab.py <v> video --hasta <s>` (`nucleo/render_parcial.py`) dibuja solo el principio; con `segmentos/parcial.json` el bloque «Render en vivo» mide el avance solo sobre ese tramo (requiere reiniciar el panel tras el cambio de `panel.py`). Protocolo y regla de preguntar al usuario: `docs/sesiones.md` § 2b.

**Bitácora de uso y rediseño (12-oct-2026)**: el panel registra cómo lo usas (clics y clics muertos, filtros, buscador, scroll, pestañas, atención real, inventario de controles; nunca letras tecleadas) con `nucleo/panel_uso.js` (servido en `/uso.js`, incluye el iframe «Canales») → `POST /api/uso` → `nucleo/datos/uso_panel/AAAA-MM-DD.jsonl` (privado, fuera de git; lógica en `nucleo/uso_panel.py`). `python nucleo/uso_panel.py estado | resumen [--dias 14] [--ui v2] [--json] | borrar --antes AAAA-MM-DD`. Cada evento lleva la versión de la interfaz (`<meta name="ui-version">` de `panel.html`). **Cada cierto tiempo di «analiza mi uso del panel»**: el skill `analizar-uso-panel` lee la bitácora, diagnostica y escribe una propuesta en `nucleo/propuestas_panel/panel_vN.html` (se prueba en `http://127.0.0.1:8765/propuesta/panel_vN.html`, con datos reales y su uso registrado como `vN`); si la adoptas, sustituye `panel.html` y se anota en `docs/panel_ui_versiones.md`. Requiere reiniciar el panel una vez (cambió `panel.py`).
**Render en vivo (4-oct-2026)**: mientras corre el render de un video, su tarjeta muestra un bloque «Render en vivo»: barra real (segmentos
terminados + los que se dibujan, rayados), video listo/total, transcurrido, ritmo («1 s de video cada 3,7 s»), segundos por segmento y procesos a la vez,
y **una fila por escena** con un cuadrito por segmento de 3 s (verde = listo, tenue = ya existía, parpadea = dibujándose, gris = pendiente), su estado y
la hora estimada en que quedará lista. Cuando una escena está completa aparece **«▶ Ver fluida»**: abre la vista previa en esa escena y pulsa solo
«Renderizar esta escena» (segundos: monta el mp4 con los segmentos ya dibujados, sin dibujar nada; el worker lo permite durante un render completo
solo si la escena no necesita dibujar nada). **Prearmado (6-oct-2026)**: montar ese mp4 tardaba ~15 s (recodifica 1080p con grano mientras el render
ocupa la CPU y el disco E:), así que el panel lo hace solo en segundo plano (`panel.prearmar`: ffmpeg en prioridad baja, 2 hilos, una escena a la vez)
en cuanto el render termina cada escena; «Ver fluida» la reproduce al instante. `cache_escenas.listar` acepta segmentos del render aún sin anotar si son
adoptables (misma regla que `sin_dibujar`) y el mp4 es más nuevo que ellos; el empaquetado vive en `cache_escenas.empaquetar_escena` (lo usa también
el motor). Mientras renderiza, la etapa «Render» sale en curso con «k/n segmentos · restantes · termina HH:MM» aunque exista un MASTER previo, y
«Ahora:» es la etapa que corre (no la primera incompleta). Si la escena está dibujada pero la vista previa no podría reutilizarla (se empezó a dibujar antes de
«última edición del código + 15 min», ver `cache_escenas.limite_adopcion`, o con otro código) sale «⚠ lista · no reutilizable» con la hora límite.
Desde el 6-oct-2026 el render completo anota **cada segmento en cuanto lo termina** (`cache_escenas.anotar_segmento`, enganchado en
`render._repartir` dentro de un bloque `# cache_escenas`, que no cuenta en la firma): si el código no cambió desde que arrancó, la escena
sale «Ver fluida» al momento, sin esperar al final ni a la regla de los 15 min.
Todo se deduce de `segmentos/` (no depende de cómo se lanzó el render): `st_ctime` = inicio de cada segmento y `st_mtime` = fin (el `os.replace`
del `.tmp.mp4` conserva la creación); el arranque sale del proceso `-m render` hijo de `fab.py <v> video|todo` (`inicio_render`). Estimación
(`calcular_render` en `panel.py`, función pura): procesos = máximo de segmentos solapados, costo = promedio de los últimos terminados, y
faltan = (segmentos pendientes + lo que resta de los que se escriben) × costo / procesos; probado reproduciendo el render de `historia_espana`
(error de la hora de término 10-40 s con ~7 min por delante; por escena, ≤ 15 s). Lo que cambia a cada segundo (`render.vivo`) no repinta la tarjeta:
`tickRender()` lo actualiza en el sitio. **El panel se reinicia para tomar cambios de `panel.py`** (el HTML se relee solo): cierra su ventana de consola y
`python fab.py panel --abrir`.

**Voz y Selección en vivo (11-oct-2026)**: mientras corre `voz` o `seleccionar` (sueltos o dentro de `todo`), la tarjeta muestra un recuadro
como el del render: barra, frase/toma en curso con su texto, tomas hechas/total, semillas, ritmo, audio generado, última toma, transcurrido y
hora de término, y una fila por escena con un cuadrito por frase (o, si se regeneran ≤ 14 frases con `--solo`, una fila por frase con un
cuadrito por toma). En la selección: fase 1/3 (Whisper escucha cada toma; cuadrito verde = CER ≤ 1,2 %, rojo = con errores), 2/3 (elige) y
3/3 (limpia y alinea palabras, `voz/final/`), con las frases a regenerar en rojo. Si `fab.py` espera la GPU de voz, dice quién la tiene
(`voz_gpu.lock`). Todo sale de disco + la línea de comandos del hijo `-m tts_gen|tts_select`: `info_voz`, `info_seleccion`, `proceso_hijo`
en `panel.py`; `vozVivoHTML`/`tickVoz` en `panel.html`.
**Fondo por canal**: cada tarjeta lleva como fondo una ilustración del canal (`nucleo/panel_fondos/<alias>.svg`, servida en `/fondo/`) y una etiqueta con su nombre. El canal sale de `panel.json` (`"canal": "<alias>"`) > canal donde se publicó > «Canal X» en el docstring del guion > tabla `CANAL_POR_VIDEO` de `panel.py` > «experimento». Canal nuevo: añadirlo a `CANALES_PANEL`, crear su SVG y una regla `.card[data-canal="<alias>"]` en `panel.html`.
**Pestaña «Estilos»**: galería con un video terminado por estilo (4 cuadros sacados con ffmpeg a `videos/<v>/previews/galeria_N.jpg` + reproductor con Range). El catálogo es `nucleo/datos/galeria.json` (campos `id`, `nombre`, `estilo`, `canal`, `video`, `archivos` de `salida/`, `desc`, `uso`, `extra`; más `sin_ejemplo` = estilos sin video terminado): **se relee en cada petición, editarlo NO exige reiniciar el panel** y las entradas cuyo video no existe se omiten solas. Al crear o mejorar un estilo, o cambiar el video de referencia, actualízalo en la misma sesión (una entrada por estilo; si hay versión nueva del estilo, el ejemplo pasa al video nuevo y el anterior se rotula «versión anterior»). Orden = el de la lista (primero los estándares vigentes por canal). Los cuadros salen solos la primera vez que se abre la pestaña.
**Vista previa en el panel** (botón «▶ Vista previa» en cada proyecto con `timeline.json`): el panel lanza bajo demanda un
`nucleo/preview_worker.py` por video (proceso aparte, solo CPU, puerto libre + token; se cierra tras 10 min sin uso y se reinicia solo si cambia
código o `timeline.json`). Dibuja con el MISMO `render.Renderizador.cuadro` del render final (lo que ves es lo que sale). Modo cuadros: barra con
forma de onda + escenas + transiciones, scrub, ←/→ cuadro, espacio reproduce con audio (`audio/final.wav`, unos 1-2 fps según la escena: el motor
cuesta 0,6-1,2 s/cuadro) y «Clip fluido»: renderiza 5-40 s en paralelo (12 procesos) con audio y lo reproduce (≈ 7 s de espera por cada segundo
de video; no lo uses a la vez que un render largo). Workers y clips viven en `videos/<v>/previews/` (ignorado por git). Al lanzar producciones
largas, ofrece abrirlo.
**«Escena fluida» (4-oct-2026)**: botón «Renderizar esta escena» (la escena bajo la línea de tiempo). El worker dibuja la escena con el
MISMO codificador del render final (`render._trozo`: 1080p, x264 crf 18, piezas de 30 cuadros repartidas entre los procesos) y deja
(1) sus **segmentos** en `videos/<v>/segmentos/seg_NNNN.mp4` (tramos de 90 cuadros que cubren la escena; los de las orillas se
completan hasta la rejilla de 3 s y los comparte la escena vecina) anotados en `segmentos/preview_origen.json`, y (2) un mp4 liviano con
audio, `previews/escena_<id>.mp4` (ancho = «Calidad»), registrado en `previews/escenas.json`. La barra de tiempo marca esas zonas (verde =
vigente, ámbar = el código cambió) y al reproducir o mover la línea dentro de ellas se usa el mp4 (fluido, con audio, también al
reabrir la ventana); fuera de ellas siguen los cuadros del motor. **El render completo las reutiliza**: `render.video` llama a
`cache_escenas.depurar()`, que conserva los segmentos cuya firma coincide con el código actual y borra los hechos con código distinto.
- **Tiempo restante (4-oct-2026)**: mientras dibuja, «Escena fluida» y «Clip fluido» muestran `faltan ≈ X (termina ≈ HH:MM)` =
  transcurrido × (1 − avance) / avance, suavizado (`etaTexto` en `panel.html`). El motor informa `transcurrido` (`t_ini` del job) para
  que no se reinicie al reabrir la ventana; con un motor anterior a este cambio usa el reloj de la ventana («Recargar motor»).
- **Firma** = contenido de los módulos que importa `render.py` (cierre de imports por `ast`: nucleo + carpeta del video, no scripts
  sueltos `_*.py`), `timeline.json`, `guion.py` y `FAB_ESTILO`. No incluye imágenes/datos sueltos: si cambias uno, «Volver a renderizar».
  `cache_escenas.py` no cuenta, y el bloque entre `# cache_escenas: inicio` y `# cache_escenas: fin` de `render.py` tampoco (ese enganche
  no cambia píxeles). **Ojo:** cualquier otra edición de un módulo del render (aunque sea un comentario) pone las escenas en ámbar y el
  render completo borra sus segmentos al arrancar; si fue neutra para los píxeles, pulsa «conservar» ANTES de renderizar el video.
- El mp4 de la escena es solo para mirar: ancho máx. 1440, x264 crf 27 con tope de bitrate (2/5/9 Mb/s según el ancho) para no llenar el
  disco; los segmentos 1080p (los que usa el render final) se guardan aparte. Si falta el mp4 de una escena vigente, «Renderizar» solo lo
  rehace desde los segmentos (segundos, sin dibujar).
- Cambiar código de UNA escena deja todas las guardadas en ámbar (la firma es global). Si no tocaste las demás, botón «No toqué esas
  escenas: conservar» (`/escenas/conservar`) las da por vigentes; la editada se renderiza de nuevo.
- **Render completo → escenas en verde (4-oct-2026)**: `render.video` anota al terminar los segmentos que dibujó con la firma del código
  al arrancar (`cache_escenas.anotar_render`; si el código cambió durante el render no anota nada) y el motor de la vista previa, al abrir
  la ventana (`/escenas`), arma sin dibujar el mp4 de las escenas con todos sus segmentos «vigentes» pero sin mp4 (`autocompletar`,
  segundos, solo con ≥ 0,4 GB libres y sin render ni clip en curso). Hace falta «Recargar motor» si el motor arrancó con código anterior.
  Antes el verde solo lo daba «Renderizar esta escena»; el render completo dejaba `segmentos/` y el MASTER pero no las marcas.
  **Ámbar ≠ error**: la firma es global, así que cualquier edición posterior de un módulo del render (de OTRA sesión, p. ej. `estilos.py`,
  o un parche a `coreo_*.py`) pone todas en ámbar aunque el MASTER esté bien.
- **Antes de `video --rehacer …` tras editar código**: `render.video` → `depurar()` BORRA todos los segmentos anotados con una firma
  distinta a la actual (no solo los tramos a rehacer). Pulsa «No toqué esas escenas: conservar» ANTES (o `cache_escenas.conservar_escenas`)
  si los cambios solo afectan a los tramos que vas a rehacer; si no, se vuelve a dibujar todo lo guardado.
- Un render completo anterior a este cambio (sin anotar) no se toca. Sus segmentos se **adoptan** al pulsar «Renderizar» si su archivo se
  empezó a escribir >15 min después de la última edición del código (`cache_escenas.adoptar`): la escena queda lista en segundos.
- No arranca si hay un render completo escribiendo `segmentos/` o queda < 1,5 GB de disco (excepción: una escena que ese render ya dejó completa y reutilizable solo se monta, no dibuja nada: `cache_escenas.sin_dibujar`); usa `procesos_seguros` (memoria virtual).
- Endpoints del worker: `/escenas`, `/escena` (POST id,w,procs,forzar), `/escena/estado`, `/escena.mp4`, `/escenas/conservar` (POST). Solo lo detienes con su propio proceso (línea de comandos con `panel.py`), no con todos los python.

**Filtro por canal y por estilo (11-oct-2026)**: dos desplegables junto a los filtros de etapa («Todos los canales» / «Todos los estilos») muestran solo los videos de un canal (`canal` de cada proyecto, misma regla que el fondo) o de un `ESTILO_VISUAL` (vacío = «(sin estilo)»); se combinan entre sí y con En curso/Terminados/Ocultos, acotan también los contadores de arriba, y cada opción lleva cuántos videos visibles tiene. Se recuerdan en el navegador (`localStorage` `fc`/`fe`). Solo `panel.html`: no hace falta reiniciar el panel.

**Ocultos (7-oct-2026)**: todo video que ya está en YouTube (registrado en `publicados` de `canales/<alias>.json`: público, programado o privado) sale OCULTO por defecto; solo aparece con el filtro «Ocultos». El botón «👁 mostrar» lo vuelve a enseñar (guarda `"oculto": false` en `videos/<v>/panel.json`); «🙈 ocultar» guarda `"oculto": true` en cualquier proyecto. No borra nada.

## Panel v2 «Lienzo» (21-oct-2026, idea del usuario a partir de MiniMax Design)
**http://127.0.0.1:8765/v2** (o `python fab.py panel --abrir --lienzo`). El mismo servidor y las mismas funciones que el clásico, pero
en un lienzo infinito: **cada video es un tablero** y cada canal un carril de color (los carriles se empacan lado a lado como un
muro; lo que está en curso va primero). Código: `nucleo/panel_v2.py` (backend) + `nucleo/panel_v2.html` (página).
- **Arriba, el sistema en vivo**: estado de la lectura, CPU (con historial), RAM, GPU (uso, VRAM, temperatura), GB libres de cada
  unidad (C:, D:, E:), E/S de disco y red, y procesos (python/ffmpeg). Clic en CPU/RAM/GPU/Procesos → núcleos de la CPU, **trabajos de
  la fábrica agrupados** (un render = `fab.py <v> video` + sus 12 procesos + ffmpeg, con su video, etapa, CPU, RAM y cuánto lleva; clic
  en la fila = sus procesos), quién usa la GPU y lo que más memoria gasta del resto del equipo. Por debajo de ~1900 px de ancho, las
  métricas van en una segunda fila. Botones: ▶ En curso (producciones en marcha), 🔔 avisos por voz (los mismos: activar, destino,
  probar, repetir), 🎨 Estilos, 📅 Canales (la pestaña de siempre en un cajón), ▤ Clásico, tema (misma clave `localStorage.t`).
- **Tablero cerrado**: arriba, al inicio de la cabecera, el botón destacado **⤢ Abrir / ⤡ Contraer** (en un tablero abierto muy ancho
  la esquina derecha queda fuera de vista); portada (miniatura de YouTube > fotograma del MASTER > hoja > última prueba > primer medio),
  barra de las 17 etapas, anillo de avance, recuadro «en vivo» si algo corre, y abajo: ▶ Video (se reproduce ahí mismo), 🎞 Montaje,
  🔍 Vista previa, 👁 Ver estilo, 📂 carpeta (abre el Explorador), 🙈/👁 ocultar.
- **Proceso en marcha** (el usuario, 21-oct): borde azul que gira alrededor de la tarjeta (`@property --giro`), insignia arriba
  «● RENDER · 41 %» (de cerca) o pastilla de avance encima (de lejos, ver zoom semántico) y marco azul en el minimapa; el grosor
  del borde crece al alejar (`--inv` = 1/zoom).
- **Tablero abierto** (⤢ Abrir o doble clic): TODO lo producido en columnas que siguen el pipeline, unidas con flechas:
  ① Guion y voz (escenas y frases con ▶ por frase = la toma elegida de `voz/final/`; las etiquetas de actuación `[sighs]` resaltadas;
  ESTADO.md legible) → ② Imágenes y clips (cada subcarpeta: `medios/`, `imagenes/`, `pegatinas/`, `hojas/`, `piezas/*`…; al pasar el
  ratón por un clip se reproduce en silencio) → ③ Música y efectos (`audio/`, `sfx/`: un solo reproductor abajo que sigue sonando
  mientras te mueves; los `.wav` de > 25 MB se convierten una vez a `.m4a` en `previews/_v2/`) → ④ Pruebas y vistas (`previews/`, lo
  último primero) → ⑤ Entrega (MASTER y otros mp4 reproducibles, miniatura, `.srt`, metadatos de `youtube.json`). Se refresca solo cada
  8 s mientras está a la vista (sirve para ver llegar los medios de Flow). Fuera: `segmentos/`, `voz/cands`, código y cachés.
- **Contraer secciones** (el usuario, 21-oct): ▾/▸ en la cabecera de cada sección (Guion, ESTADO.md, `medios`, `audio`, `previews`,
  el video…) y de cada columna. **La regla vale para esa sección en TODOS los tableros**, también en los que se abran después
  (clave por tipo o carpeta: `guion`, `g:medios`, `col:guion`…; `localStorage` `v2pleg`). Se aplica en el sitio, sin redibujar
  (un video que suena no se corta).
- **Zoom semántico** (el usuario, 21-oct: «de lejos se ve raro: menos texto, más visual»): **cerca** (≥ 70 %) todo; **medio** (40-70 %)
  sin letra menuda ni botones salvo ⤢; **lejos** (< 40 %) solo lo visual: portadas, miniaturas, etapas en color, el borde azul de lo que
  corre y los carriles; las secciones de texto se vuelven un bloque con icono (📝 guion · 📋 ESTADO · 🎵 audio · 📺 YouTube). En medio y
  lejos **el título sale al pasar el ratón** (`#tip`; probé pastillas de título fijas y al usuario le gustó más así) y **solo lo que
  está en marcha** lleva ENCIMA de su tarjeta una pastilla de avance a tamaño fijo de pantalla (capa `#etiquetas`): título, barra
  gruesa y «RENDER · 49 % · termina 15:07» (la hora sale del `detalle` de la etapa), legible hasta el 16 %. Los tableros no cambian
  de tamaño entre niveles (no se reacomoda nada al hacer zoom).
- **Nitidez**: `will-change: transform` solo mientras te mueves; con él fijo Chrome estiraba una imagen del lienzo al hacer zoom
  (texto borroso). Al detenerse (~160 ms) se quita, la posición se redondea a píxel y las miniaturas a la vista piden una versión
  mayor si se muestran más grandes que su archivo (de 160 en 160 px, hasta 960).
- **Arrastrar nunca selecciona texto** (`user-select:none` en el lienzo + `preventDefault` en `pointerdown`); para copiar, el inspector
  y el visor. Arrastrar mueve desde cualquier parte salvo botones, reproductores y la barra de las listas.
- **Imágenes por turnos**: máx. 6 a la vez, lo último que entró a la vista primero, con un reintento. El servidor del panel solo
  encolaba 5 conexiones (valor de Python) y con la CPU al 100 % Windows rechazaba el resto: `panel.py` ahora usa 128.
- **Clic** en cualquier archivo → inspector a la derecha (vista grande, medidas reales, tamaño, fecha, ⤢ Ver grande, ↗ Abrir aparte,
  📂 Mostrar en carpeta, ⧉ Copiar ruta). **Doble clic** → visor a pantalla completa con ← → por toda la carpeta. Clic en la cabecera
  de un tablero → inspector del proyecto (etapas con detalle, «Siguiente: comando + copiar», último log, botones).
- **Montaje, Vista previa y Muestra son los del clásico**, incrustados: el lienzo abre `/?embed=montaje|previa|muestra&v=<video>` (modo
  «embebido» de `panel.html`: solo ese diálogo, fondo transparente; al cerrarlo avisa con `postMessage` y el lienzo lo quita). Cualquier
  mejora a esos diálogos en `panel.html` sale en los dos paneles.
- **Moverse**: arrastrar, rueda = zoom (botón 🖱 para que la rueda mueva), Ctrl+rueda/pellizco, minimapa (clic para ir), F = todo,
  1 = 100 %, + −, flechas, / = buscar, Esc. La lista de la izquierda (filtros En curso/Sin terminar/Terminados/Ocultos, canal, estilo,
  buscador que atenúa el resto) vuela al tablero. Se recuerdan vista, tableros abiertos y filtros (`localStorage` `v2*`). `/v2#v=<video>`
  abre ese tablero.
- **Backend** (`panel_v2.py`; panel.py lo **recarga solo si cambia**, así que editarlo NO exige reiniciar el panel; `panel.html`/
  `panel_v2.html` se releen en cada carga): `/api/v2/estado` (el estado de `/api/estado` **al instante**: devuelve el último calculado y
  calcula el siguiente en segundo plano; el 21-oct, con un render a CPU 100 %, `/api/estado` tardó 250 s), `/api/v2/sistema` (lo mide
  un hilo cada 2 s mientras alguien mira; los procesos salen de UNA llamada a Windows, `NtQuerySystemInformation`, porque psutil tardaba
  segundos por proceso protegido y `tasklist` 5 minutos), `/api/v2/portadas`, `/api/v2/recursos?video=`, `/api/v2/guion?video=`,
  `/v2/archivo/<v>/<ruta>` (con Range; solo extensiones de medios/texto y dentro del video, también a través de junctions),
  `/v2/mini/<v>/<ruta>?w=` (miniaturas en `previews/_v2/`, máx. 3 a la vez para no estorbar a un render), `/v2/oir/<v>/<ruta>`,
  `POST /api/v2/revelar`. Solo lee, salvo esas cachés y el Explorador.
- **Videos cuya CARPETA ENTERA es un junction** (los 28 movidos a `E:\FabricaAnimaciones\videos_desde_C` el 24-oct): hasta el
  26-oct-2026 `_car_video` exigía que la ruta real colgara de `videos/`, así que el ▶ Video, el Montaje y los recursos del lienzo
  daban 404 (el reproductor se quedaba en 0:00, `wow_pistas_futuro`). Ahora se valida el NOMBRE (una carpeta, sin `/ \ :`) y se
  sigue el enlace: `panel_v2._car` (vale sin reiniciar, el módulo se recarga solo) y `panel._car_video` (vale al reiniciar el panel).
- Registra el uso como `v2-lienzo` en la bitácora (`/uso.js`). Cambios en `panel.py` (rutas `/v2`, `--lienzo`, Estilos robusto, cola de 128):
  el panel en marcha los toma **cuando el usuario lo reinicie** (nunca lo reinicia Claude).

## Panel remoto: el lienzo en el celular fuera de casa (21-oct-2026, pedido del usuario)
`python fab.py panel --remoto` → levanta (si no corren) una **puerta con clave** (`nucleo/panel_remoto.py`, 127.0.0.1:8770) y un
**túnel ngrok**, e imprime el enlace `https://<algo>.ngrok-free.app/entrar?k=<clave>`: se abre una vez en el celular (cookie de
30 días) y luego basta `<url>/v2`. `--tunel cloudflared` (sin cuenta ni límites; URL nueva cada vez) · `--nueva-clave` · `estado` · `parar`.
- **El panel no se toca ni se reinicia**: la puerta reenvía a 127.0.0.1:8765, o a 8766 si el de 8765 es anterior al lienzo (el
  21-oct el de 8765 seguía sin `/v2`; el de 8766, `--sin-voz`, sí lo tiene). Se revisa cada minuto.
- Puerta y túnel se lanzan desacoplados (siguen vivos al cerrar la terminal); clave y PIDs en `panel_remoto.json` (raíz, fuera de
  git), registros `panel_remoto.log` / `panel_remoto_tunel.log`. Sin cookie todo da 401 (página «Entrar»); 8 claves malas = 10 min fuera.
- La puerta **comprime** JSON/HTML/JS y lleva la Vista previa del clásico a su trabajador por `/_pv/<puerto>/…` (solo puertos que
  el panel anunció en `/api/preview`; `panel.html` usa esa ruta cuando no está en 127.0.0.1). `/` lleva al lienzo; el clásico,
  `/?clasico`.
- **Peso**: `/api/v2/estado` ya no manda `secuencia.beats` (era el 72 % de ~800 KB) y con `?si=<huella>` sin cambios devuelve
  solo avisos/voz/sistema (~300 B). Por el túnel el lienzo pregunta cada 8 s (no 3/2) y nada con la pestaña de fondo.
- **Lienzo en el celular** (`panel_v2.html`, clases `html.remoto` / `html.tactil`): un dedo mueve, pellizco acerca, **doble toque**
  abre un tablero (el toque sencillo espera 340 ms por si es doble); el detalle sube como **hoja desde abajo**; la lista ☰ con velo
  (tocar un video la cierra); botones de 36-40 px; sin «📂 carpeta» por el túnel (abriría el Explorador en casa); horizontal = una
  sola fila arriba. Probado con Chrome emulando iPhone por la URL pública: lienzo, lista, hoja, tablero, Montaje, Canales, Procesos.
- **Dirección fija en el dominio** (21-oct, el usuario ofreció su dominio): `--dominio clicknbusiness.com.mx/fabrica` (queda en la
  config). El hosting (HostGator compartido, solo FTP) no puede correr el panel, así que `fabrica/` es solo una página que reenvía
  al túnel de hoy; se resube sola cuando cambia la URL de ngrok (con el módulo FTP de `C:\CNB`, cuyas credenciales nunca se leen
  aquí; solo toca esa carpeta, marcada con `fab_puerta.txt`; `noindex` + `no-store`). La clave no va al servidor: el primer
  enlace `…/fabrica/#k=<clave>` la deja en el `localStorage` de ESE celular y de ahí en adelante `clicknbusiness.com.mx/fabrica`
  entra solo (`#olvidar` la borra). Un subdominio con el panel «de verdad» exigiría DNS en Cloudflare o ngrok de pago.
- **ngrok gratis**: aviso «You are about to visit…» la primera vez (tocar *Visit Site*), URL nueva si ngrok se reinicia (volver a
  correr el comando) y cupo mensual de datos y peticiones; si se agota, `--tunel cloudflared`.

## App del teléfono: panel móvil, Fábrica 3D y APK (28-oct-2026, pedido del usuario)
Todo en `nucleo/app_movil/`, servido por `panel_v2.py` (se recarga solo: **no hay que reiniciar el panel**):
- **Panel móvil** `panel.html` → `/v2/movil` (por la puerta: `/m` o `/movil`; dominio: **`clicknbusiness.com.mx/panel/`**).
  Pestañas Ahora / En curso / Listos / Todos (+ deslizar), chips por canal, anillos CPU/RAM/GPU/C:, tarjeta por video con
  portada, barra, pista de etapas y caja «en vivo» (render, voz/selección, Flow o el proceso de `fab.py` que trabaja en ese
  video, con reloj de término); hoja de detalle (etapas, procesos, registro, ESTADO.md); **🎞 Montaje** a pantalla completa
  (`/?embed=montaje&v=`) y ▶ MASTER. Avisa con toast + SFX (WebAudio sintetizado, 🔇 por defecto) + vibración + confeti
  cuando una etapa termina. Lee `/api/v2/estado?si=` cada 6 s y `/api/v2/sistema` cada 10 s; solo lee.
- **Fábrica 3D** `juego.html` → `/v2/juego` (puerta `/juego`; dominio `clicknbusiness.com.mx/juego/`), three.js r160 de
  `tactica3d/vendor` (alias `/v2/app/three.module.min.js`). Nave industrial sin techo: hasta 18 **celdas** (lo que trabaja,
  lo que está a medias y lo último subido) con pantalla = portada, torre de etapas (un bloque por etapa; azul late = en curso,
  «pop» al terminar), brazo robot + banda + baliza + chispas cuando trabaja, trofeo ▶ si ya está en YouTube. Al entrar, el
  **estudio** del video: holograma de etapas y 7 estaciones (Guion + ESTADO.md, Cabina de voz = cada frase con su toma,
  Rocola = audio vía `/v2/oir`, Galería, Sala de clips, Cine = Montaje, Muelle = MASTER/miniaturas) y cuadros con sus imágenes.
  Recepción: Reactor (CPU/GPU de la PC), Trivia («¿de qué video es esta imagen?»), tablero de órdenes y Taquilla.
  Progresión en el `localStorage` del teléfono (`fab3d`): XP y rangos (Becario→Leyenda), créditos 🪙, bobinas 🎞 que sueltan
  las celdas que trabajan, 3 órdenes al día (+ bono), racha, 15 medallas, tienda de pintura/sombreros/estelas por nivel,
  «guion roto» (completar la palabra) y +60 XP por **presenciar** una etapa que termina. `window.FAB` = ganchos de depuración.
- **La Aldea** `aldea.html` → `/v2/aldea` (puerta `/juego` y `/aldea`; dominio `clicknbusiness.com.mx/juego/`; la Fábrica 3D
  pasó a `/fabrica3d`). Pedido del usuario: «tipo Age of Empires», «escenario bonito como Foundation», «NPC que van por los
  recursos», «destinar NPC a cada proyecto y pausar uno». Valle con relieve, lago, bosques instanciados (pinos, robles,
  abedules), 5 000 hojas de pasto, flores, caminos curvos, cielo con degradado, sol con sombras que siguen a la cámara y
  «siempre de día» u «hora real». Cada video = **obra** en un lote (anillos de 8 y 12) con un plano de ~17 secciones según el
  canal (casa · castillo para Warcraft/Gaming · torre para Runa/LogIA/Neón/sin canal); las secciones se reparten entre las
  etapas: 🟦 plano = la PC aún no llega, 🟨 lista para construir, sube con andamio mientras la levantan, sólida = hecha.
  **La PC manda el tope y los aldeanos el ritmo**: leñadores, canteros y mineros llevan 🪵🪨🪙 al almacén; los constructores
  de cada obra (−/+, ⏸ Pausar, 🎯 Enfocar = pausa las demás) acarrean el material y gastan 1 unidad por golpe. Todo vive en
  el teléfono (`localStorage` «aldea»; al volver, «mientras no estabas» simula hasta 4 h).
  **Ciudadela (29-oct, pedido del usuario):** en el valle solo quedan las obras SIN terminar; las terminadas (todas sus secciones
  + video subido o al 100 %; los subidos que nunca pasaron por el juego cuentan como terminados) se mudan a otro valle
  (botón 🏯, `x = CIU_X`): anillos de 62 lotes con los más recientes, trofeo, calles y alameda; todos sus edificios se funden
  en ~45 mallas por material (`fusiona()`) y el valle no se dibuja estando allí. Al terminar la última sección: fuegos y a los
  8 s se muda. **Cámara RTS:** mira a un punto suavizado (`CAM.sx/sz/sy`) y se coloca siempre a la misma distancia y ángulo
  de él → al arrastrar se desliza sin girar; el giro con dos dedos va hacia donde giran los dedos.
  **Etiquetas vivas y elementos del video (29-oct, pedido del usuario: «aburridos sin animación»; «que cada edificio sea
  diferente y tenga sus elementos del video»):** sobre cada obra una tarjeta HTML (`#etqs`, `hazEtiqueta/pintaEtiqueta`) que
  sigue al edificio en pantalla, con miniatura, barras 🎬/🏗 con rayas en movimiento, % que cuenta, chip animado (🔨 trabajando,
  🧱 lista, ⚠ falta material, ⏳ espera, ⚙️ la PC en vivo) y 👷 por constructor; de lejos se encoge a un anillo con el %. Los
  videos sin subir que el juego ve por primera vez arrancan en los cimientos. Cada obra pide `/api/v2/recursos` y toma hasta 10
  fotos (clips/imágenes) y 8 pegatinas: esperan en el **acopio** junto al solar y se **pegan en las paredes** (anclas halladas
  por rayos contra los muros, `calculaAnclas`) al construirse la sección; **cartel de obra** con la portada; los constructores
  a veces cargan un cuadro; matiz de color propio por video; al acercarse se ve más de cerca (la isométrica no se inclina). En la
  Ciudadela cada edificio lleva su portada en un cartel.
  **Vista isométrica low poly (29-oct, el usuario con 3 referencias «cute low poly»):** la vista de estratega es una cámara
  ORTOGRÁFICA fija (yaw 45°, 35,26°, `CAM_O`, sin giro; zoom = tamaño del encuadre `CAM.d` 22-130, `distCam()` para escalar
  etiquetas/sonidos) y el capataz usa la de perspectiva (`CAM_P`). Estilo: `flatShading` en todos los materiales, terreno con un
  color por triángulo (`facetas()`), verdes vivos, sin briznas de pasto, árboles en cono de 6 caras y copas icosaedro,
  rocas marrones, caminos como cintas (`cintas()`), sin tone mapping, sol alto (13 h). **Solo isométrica (29-oct, el usuario: «más plano como
  las referencias, todo se tiene que poder apreciar desde la vista satelital»):** sin tercera persona (`#modo/#joy/#accion`
  ocultos; el capataz se manda tocando), relieve ×0,28, sin flores, vallas ni nubes; fotos y pegatinas solo en paredes que miran
  a la cámara (`VISTA`), cartel de obra y acopio colocados de su lado (`ponEnVista`); zoom hasta 150.
  **Casillas (29-oct, referencias del usuario de islas isométricas de bloques):** el terreno es una ISLA de casillas de 4×4
  (`construyeCasillas`: tres InstancedMesh = tapa del color de la casilla, borde casi del mismo tono para una rejilla sutil y
  cuerpo de tierra hasta y=-8) sobre fondo pastel `#7fd6e0`; `altura()` devuelve la altura de la casilla (escalones de 1,2;
  el relieve suave queda en `alturaSuave`), agua = casillas azules más bajas, calles rectas por casillas (`trazaCalles`),
  lotes y obras alineados a la rejilla, pinos de dos pisos; la Ciudadela igual (`infoCiu`). HUD «cute»: fichas de recursos
  de crema con burbuja de color y botones gorditos con canto de color que se hunden al tocarlos (`.rb.madera`). Capataz en tercera persona (🧍,
  joystick + arrastrar para girar) o mandado desde la vista RTS tocando suelo/árbol/roca; monedas sobre las obras con la PC
  trabajando; Ayuntamiento con monumentos (renta de oro, +aldeanos), mejoras y edades por nivel. **No toca la PC**: pausar
  una obra no pausa el video real. `window.ALDEA` = ganchos de depuración.
- **Aviso de actualización** (`actualiza.js`, en las tres páginas): lee `version.json` (público). Si cambió `web.version`
  desde la última visita en ese teléfono → «🆕 ¡Actualización!» con `web.notas` (**al cambiar algo para el usuario, subir
  `web.version` y escribir las notas**). Si la app Android trae un `v=<versionCode>` menor que `apk.codigo` (o ninguno: la
  primera APK) → «📲 Hay una app nueva» con descarga pública `clicknbusiness.com.mx/panel/fabrica.apk`.
- **Rendimiento en el teléfono** (28-oct, el usuario notó lag al deslizar): nada de `backdrop-filter` en elementos fijos,
  ni bordes animados con `mask`/`@property`, ni fondos de pantalla completa animados; latidos solo con `opacity`.
- **APK Android** `android/construir_apk.py` (sin Gradle: aapt2 + javac + d8 + zipalign + apksigner del SDK de la PC; ~10 s):
  WebView `mx.clicknbusiness.fabrica` que abre `clicknbusiness.com.mx/panel/`; agente `FabricaApp/1.0` = **ngrok no muestra
  su aviso**; video a pantalla completa, atrás = historial, pantalla siempre encendida. Sale `nucleo/app_movil/fabrica.apk`
  (fuera de git; se baja desde el panel: **📲 → Descargar APK**, o sin clave en `clicknbusiness.com.mx/panel/fabrica.apk`; `--nota "…"` = novedades del aviso; sube sola al dominio; `versionCode` = minutos desde 1970). La llave `android/fabrica.keystore` (fuera de
  git) se reutiliza: si se pierde, hay que desinstalar la app vieja. Tras tocar `MainActivity.java`, volver a correr el script.
- **Puerta** (`panel_remoto.py`): atajos `/m`, `/movil`, `/juego`; sin clave solo pasan `/v2/app/*.png|webmanifest|js`
  (instalar la app web). El dominio publica `fabrica/`, `panel/` y `juego/` (`DOMINIO_EXTRAS`; la página lleva `&ir=` al
  túnel). `--republicar` las sube aunque la URL del túnel no haya cambiado. Cambios en la puerta = relanzarla (no el panel).

## Estudio Amaya: la app de su hija (10-nov-2026, pedido del usuario)

App Android para **Amaya** (12 años, Galaxy S20 Ultra): habla con Claude desde su teléfono y la fábrica
le hace el video, SIEMPRE con el estilo y la voz de su canal **Amaya Vibes** (scrapbook coquette + Regina). «Que se note que es para Amaya, hecha por su papá Edson». Todo en `nucleo/amaya/`; sus datos en
`amaya_estudio/` (raíz, **fuera de git**: chats, fotos, audios, trabajos, `config.json`).
- **Tutorial y «Reiniciar la app»** (el usuario, 10-nov-2026): la primera vez (clave `amaya_tuto_v1` del localStorage) sale
  la carta de papá + 4 láminas que se pasan con un toque (escribir, 🎤/📷, la ficha y «🎬 ¡Crear mi video!», Mis videos).
  Aprende → «🔄 Reiniciar la app» (hoja de confirmación propia, no `confirm()`): `POST /api/reiniciar` archiva `chat.json` en
  `chats_viejos/`, sesión nueva de la guía, conserva `avances_vistos` (si no, los avances recientes volverían a llenar el chat);
  borra las claves `amaya_*` del teléfono y vuelve a enseñar el tutorial. No toca videos, trabajos ni fotos. La APK no cambia
  (la página va con `no-store`).
- **Solo 3 pestañas: 💬 Crear (chat), 🎬 Mis videos, ✨ Aprende** (el usuario, 10-nov-2026: «ya no permitas nuevos estilos…
  de la voz igual»). Sin pestañas Estilos ni Voces, sin estilos propios ni «Mi frase». Estilo y voz fijos en el servidor:
  `ESTILO_CANAL` (coquette → `docs/estilo_scrapbook_coquette.md`, ejemplo `videos/amaya_navidad/`) y `config.json` → `canal`
  (`alias`, `nombre`, `voz`, `voz_nombre`; se cambia ahí si algún día cambia su voz). `crear_trabajo` los fuerza en la ficha
  aunque la guía mande otra cosa; `POST /api/estilos` responde error.

- **Servidor** `nucleo/amaya/servidor.py` (127.0.0.1:**8795**, stdlib). `python fab.py amaya [--abrir]` lo lanza desacoplado si
  no corre (también lo despierta la puerta sola). Registro: `amaya_estudio/servidor.log` y `servidor_salida.log`.
  - **Guía** (el chat): `claude -p` con `modelo_guia` (sonnet), SIN herramientas, con `guia.md` + «Su canal» (estilo y voz fijos:
    no los pregunta); contesta con `[[opciones:]]` y la `[[ficha]]` (idea, duración, formato) con «🎬 ¡Crear mi video!».
  - **Producción** (botón Crear): `claude -p` completo en la raíz con `--append-system-prompt-file produccion.md`,
    `--permission-mode bypassPermissions` y `--disallowedTools DENEGADOS` (sin git push/commit, sin `yt`, `panel`, `envivo`,
    `limpiar`, `compartir`, Facebook, taskkill, ni editar `nucleo/`, `canales/`, `docs/`, `fab.py`, `CLAUDE.md`);
    `FAB_CORTE_CONTEXTO=0`; cola de 1; avances a su app con `nucleo/amaya/avance.py <trabajo> "…"` / `--listo`; aviso a papá.
  - **Avances = mensajes en su chat** (pedido del usuario, 10-nov-2026): `avance.py <trabajo> "🎨 …" [--imagen a.jpg b.png …] [--voz "frase corta"]`. Una imagen va tal cual; 2-9 se arman en una HOJA en cuadrícula (como el taller/lienzo). Solo imágenes de `videos/` o `amaya_estudio/` (comprobado con abspath: cada video es junction a E:). La nota de voz sale con la voz de SU video (ElevenLabs turbo, ≤ 160 letras, mp3 64 kbps; tope `limites.audios_por_video` = 5). Todo cae en `amaya_estudio/trabajos/media/`; el servidor (`avances_al_chat`, en cada sondeo y en el vigilante) los vuelve mensajes `avance: true` con burbuja rosa «🏭 Desde la fábrica · <título>», nota de voz con ondas y visor a pantalla completa (atrás lo cierra); los seguidos se agrupan. La guía no los recibe como respuestas suyas (solo el último en su nota de estado). Cuándo mandar cada cosa: regla 7 de `produccion.md`.
    Los videos se llaman `videos/amaya_<tema>/`, son del canal `canal_amaya` pero **la producción NO los sube: los sube
    papá desde su PC** cuando los revisa; versión 720p para el teléfono.
  - **Límites por día** en `amaya_estudio/config.json` → `limites` (120 mensajes, 2 videos, 5 notas de voz por video); ahí mismo la
    carta de papá (`carta`), la `firma` y `avisar_a_papa`. Se editan a mano; el servidor los lee en cada petición.
  - `estilos.json`/`voces.json` y las rutas de estilos propios siguen en el código pero la app ya no los usa. Fotos (Pillow) y
    notas de voz de ella (faster-whisper small, CPU) siguen igual.
- **Puerta** (`nucleo/panel_remoto.py`): `/amaya/…` → 8795 quitando el prefijo (`app.html` usa rutas relativas). **Llave
  propia** `clave_amaya` en `panel_remoto.json` (cookie `fab_amaya`, 1 año, `Path=/amaya`) que SOLO abre `/amaya/`; la de papá
  también entra. `/entrar?k=<llave de Amaya>` siempre manda a `/amaya/`. Sin llave pasan `ping.png` (lo contesta la puerta y
  despierta el estudio), el manifest y los iconos. Cambios en la puerta = relanzar SOLO la puerta (`taskkill` de
  `puerta_pid` + `python fab.py panel --remoto --republicar`), nunca el panel.
- **Dominio** `https://clicknbusiness.com.mx/amaya/` (página propia, se republica con las demás al cambiar el túnel): guarda la
  llave del `#k=` en `localStorage["amaya_k"]`, hace ping (`fetch` con `ngrok-skip-browser-warning`; la puerta contesta el
  preflight `OPTIONS`) y entra; si no contesta en 12 s: «La fábrica está dormida 😴 — pídele a papá que la despierte» con
  Reintentar. En un navegador normal ngrok gratis enseña su aviso «Visit Site» una vez; la APK no (agente propio).
- **APK** `python nucleo/amaya/android/construir_apk.py` → `nucleo/amaya/android/amaya.apk` (≈ 60 KB, fuera de git; receta y
  llave de firma de `nucleo/app_movil/android/`). Paquete `mx.clicknbusiness.amaya`, «Estudio Amaya», icono de `icono.py`.
  Lleva DENTRO la llave de Amaya (`#k=` en la URL de inicio): **nunca subirla al dominio**; se manda por Rayo. Agente
  `AmayaApp/1.0` (ngrok sin aviso), selector de fotos, micrófono (permiso RECORD_AUDIO al primer audio), descargas con
  DownloadManager + cookie → `Películas/Estudio Amaya/`, atrás = historial, pantalla propia «Sin conexión». Si cambia la
  llave o `MainActivity.java`: recompilar e instalar encima (misma firma).
- Si algo falla: ¿responde `http://127.0.0.1:8795/`? (`python fab.py amaya`) · ¿la puerta y el túnel? (`python fab.py panel
  --remoto estado`) · en el teléfono, «dormida» = PC apagada o túnel caído.

## Pestaña «⚡ Máquina» (3-dic-2026, pedido del usuario)
En qué trabajan la CPU y la GPU, qué espera turno y cuánto tarda cada cosa, de TODOS los proyectos y sesiones a la vez.
- **Archivos:** `nucleo/maquina.py` (medición + cola + historial; endpoints `/api/v2/maquina[?desde=t][&hist=1][&mini=1]` y
  `/v2/maquina.js`, servidos por `panel_v2.get`) · `nucleo/panel_maquina.js` (la vista; inyecta su propio CSS) · en
  `panel.html`: la tira `#maq-mini` (visible en todas las pestañas; clic = abre la pestaña) y la pestaña `#vista-maq`.
  **Sin reiniciar el panel:** `panel_v2` recarga `maquina.py` cuando cambia su fecha, y el `.js` se lee en cada carga.
- **🙈 Ocultar trabajos (18-dic, el usuario: «quiero la opción de ocultar procesos como ese de guardián»):** cada tarjeta de
  «Trabajando ahora» trae «🙈 Ocultar» (acción `ocultar_trab` en `/api/v2/maquina/accion`): solo esconde la tarjeta, el
  proceso sigue igual. Lista en `nucleo/datos/maquina/maquina_trab_ocultos.json` ({id: etiqueta}; los agrupados por nombre,
  como `guardian_gpu.py`, conservan su id aunque reinicien). Junto al título sale «👁 N ocultos» → los muestra otra vez
  (`mostrar_trab` con `todos`). Ese día se ocultó el guardián y se cerró un `python -m tts_gen` HUÉRFANO de
  `jch_qc_negocios` (suspendido desde las 9:15, padre muerto, el video ya tenía su MASTER): una tarjeta con horas de
  «tarda más de lo normal» y 0 % de CPU/GPU = revisar si su proceso sigue vivo y de quién es antes de esperar.
- **Medición:** un hilo (`maquina-monitor`) cada 2 s si alguien mira y 5 s si no. Un «trabajo» = proceso de la fábrica
  (python, ffmpeg, yt-dlp, node, blender, realesrgan) cuyo padre no lo es, más todos sus hijos; su tipo sale de la línea de
  comandos (`TIPOS`: voz, selección, idioma, Whisper, render, montaje, fx, mezcla, final, reescalado, descargas…) y el video
  de la línea o de la carpeta donde corre. CPU por diferencia de tiempos de proceso, RAM, GPU por proceso con
  `nvidia-smi pmon` (en Windows no da VRAM por proceso). Lo de fondo (panel, Profeta, vigías, puentes) = «Servicios»; lo
  ajeno (navegador, Claude, wow.export…) = «Otros programas». Las tandas de descargas/ffmpeg se agrupan en una tarjeta «×N».
- **Cola:** sale de `nucleo/atlas3d/turno.py` (cada turno anota su estado en `nucleo/datos/maquina/cola/turno_<pid>.json`:
  comandos, cuál corre, a quién espera) y de los `fab.py … voz/seleccionar` detenidos en el candado de voz. Se simula en
  orden: lo que usa GPU espera a que acabe lo de GPU de otro video y, cuando la GPU se libera, entra el turno que LLEGÓ
  primero (la regla de `turno.py` desde el 3-dic; una cadena conserva su lugar entre comandos); cada renglón trae
  «empieza ≈ / dura ≈ / termina ≈» y a quién espera.
- **Tiempos:** tres fuentes, con su insignia: **medido** (avance real del render/voz que ya calcula el panel), **≈ N×**
  (mediana de las veces anteriores del mismo tipo; por segundo de video en render/voz/mezcla…) y **a ojo** (`DEFECTO`, hasta
  que haya historial). Si un trabajo pasa de lo típico, la barra se vuelve ámbar con «tarda más de lo normal +X». Todo se
  recalcula en cada lectura.
- **Datos** (privados, en `.gitignore`): `nucleo/datos/maquina/historial.jsonl` (un renglón por trabajo terminado de ≥ 8 s:
  tipo, video, duración, CPU/GPU/RAM medias, espera) y `uso_AAAA-MM-DD.jsonl` (promedio por minuto de CPU/GPU/RAM/red).
- **Vista:** titular en una frase · anillos CPU/GPU/RAM/VRAM con gráfica de 10 min · núcleos, discos y red · «¿Quién usa la
  CPU/GPU?» · tarjetas de lo que corre (lleva / faltan / termina, palomita al acabar) · cinta de la cola · línea del tiempo
  GPU/CPU/Red (1/3/8/24 h, lo pasado + lo que corre + lo que viene, con la curva de uso real detrás; las tandas seguidas se
  juntan en un bloque «×N» y cada carril tiene tope de 4 filas) · «¿En qué se va el tiempo?» (7 días) · «Lo que terminó hoy».
- **🤖 Claude leyendo y escribiendo como proceso** (4-dic, el usuario: «que también se vean las cosas que hace Claude cuando
  el tiempo se gasta en esperar que termine de leer/escribir»): `_linea_cl` mide el tiempo de MODELO de cada sesión = de tu
  mensaje o del resultado de una herramienta al último renglón de la respuesta (lo que corre la herramienta no cuenta: ya es
  su proceso). Respuestas seguidas con herramientas < 20 s (`CM_HUECO`) = un bloque; un tramo > 900 s no cuenta. Cada bloque
  ≥ 8 s va a `historial.jsonl` como `tipo: "claude"` (`dur` = solo tiempo de modelo; `ini`/`fin` = la racha; `sub` = la
  sesión; `ses`, `resp`, `sal`). `datos/maquina/claude_ult.json` guarda hasta dónde se registró cada sesión, para no repetir
  al releer (caché nueva, panel reiniciado); la primera vez rellena lo de los últimos 6 MB de cada sesión abierta. Vista:
  carril **Claude** en la línea del tiempo (sin curva; el bloque vivo = sesión trabajando con tramo en los últimos 45 s),
  fila propia en «¿En qué se va el tiempo?» y en «Lo que terminó hoy» (agrupada por sesión). No suena ni entra a la cola.
- **Nunca espera al escaneo de proyectos:** con la CPU al 100 % `estado()` tarda ~45 s; la Máquina usa el último que tenga el
  panel y pide otro en segundo plano. El texto visible pasa por `agente_vivo.tapar` y no manda líneas de comandos crudas
  (el panel remoto la reenvía).
- **En el celular** (3-dic-2026, pedido del usuario): **`clicknbusiness.com.mx/maquina/`** (carpeta de `DOMINIO_EXTRAS`
  que reenvía al túnel de hoy; entra sola si ese celular ya guardó la clave con `…/fabrica/#k=`) · por la puerta `/maquina`
  (`ATAJOS`) · en la PC `/v2/maquina`. Es `nucleo/panel_maquina.html` (cabecera fija, ◐ tema, 🏭 vuelve al panel móvil) con
  la MISMA vista; en el panel móvil, los anillos de arriba y el botón «⚡ Máquina» la abren. A ≤ 640 px: dos anillos por
  fila, tarjetas a lo ancho, eje con menos horas, y tocar un bloque de la línea del tiempo abre su ficha (no hay ratón).
  **Por el túnel** pregunta cada 5 s (local 2 s), el historial cada 90 s y nada con la pantalla apagada; cada lectura ~11 KB
  (~2 KB con gzip de la puerta). Requiere `python fab.py panel --remoto` encendido; ngrok gratis pide «Visit Site» con cada
  URL nueva (la app Android no).
- **Cola agrupada** (4-dic): los pasos seguidos de un mismo `turno.py` van en UNA tarjeta («N pasos», barra de pasos y lista
  plegable con la hora de cada uno). Un ayudante de sesión (script del scratchpad) con ≥ 10 % de CPU/GPU cuenta como
  trabajo, no como servicio (tipo nuevo 🔎 OCR).
- **🤖 Sesiones de Claude** (4-dic, pedido del usuario: ver cuellos de botella): una tarjeta por sesión de Claude Code que
  trabaja o tiene algo lanzado; las que están en reposo, en una fila de pastillas. Datos: la ficha
  `~/.claude/sessions/<pid>.json` (título, carpeta, busy/idle; los `.key` NUNCA se leen) y su historial
  `~/.claude/projects/<carpeta>/<id>.jsonl`, leído por partes (la 1.ª vez solo los últimos 6 MB) y del que solo se toman
  horas, herramientas y tokens (y desde el 4-dic el texto, ver «Tarjetas DETALLADAS»). Muestra turno en curso, herramientas,
  tokens escritos, contexto (barra contra los 350 mil en que compacta), CPU/RAM de su árbol de procesos, «Lanzó» (los
  trabajos/turnos de la fábrica que salen de esa sesión) y la duración de sus últimos turnos. Sus procesos salen de «Otros
  programas» y forman el segmento «Sesiones de Claude» de «¿Quién usa la CPU?»; la app de escritorio queda como «Claude (la app)».
  Desde el 4-dic cada tarjeta suma «tokens del turno» (todo lo procesado, caché incluida) y «última hora» (la sesión + sus subagentes).
  **Tarjetas DETALLADAS** (4-dic, pedido del usuario: «un vistazo general de todas las sesiones, su estado, qué dijo la última
  vez y qué pensó» sin navegar la barra lateral): conmutador «Compactas | Detalladas» en el título (se recuerda en
  `localStorage.mqSesDet`; por defecto Detalladas). Detalladas = TODAS las sesiones como tarjeta (las de reposo atenuadas;
  primero las que trabajan, luego las que te dejaron pregunta, orden quieto para que no salten) con: barra del plan
  (`update_plan`: pasos hechos / en curso, «Paso 4/7 …»), 🗣 lo último que le pediste, 💬 lo último que dijo Claude,
  💭 lo que pensó («pensando…» animado si es lo más reciente), ✅ el cierre del turno (`wrap_up`: recap y «Te pregunta: …»;
  la tarjeta se pinta ámbar y su chip dice «❓ te espera») y las últimas herramientas como fichas. Borde giratorio en las
  que trabajan; lo nuevo entra con animación. Clic en la tarjeta → **cajón «Ver todo»**: plan con palomitas, cierre del turno,
  último mensaje con markdown ligero, lo que pensó y lo que pediste completos (≤ 6000 letras), línea del tiempo de las
  últimas 24 herramientas y barras de los turnos; se refresca cada 3 s (6 s por el túnel) con
  `GET /api/v2/maquina/sesion?id=<sessionId>` (`maquina.sesion_detalle`). AHORA SÍ se lee el texto del historial
  (`_linea_cl`: bloques `text`, `thinking`, el mensaje del usuario sin `<system-reminder>`, entradas de `update_plan` y
  `wrap_up`), pasado por `_tapar` (llaves); `<task-notification>`, `<side-sessions-event>` y el resumen de compactación no
  cuentan como «lo que pediste»: van a la actividad como 🔔. En la lectura de cada 1-2 s solo van recortes (~300 letras).
  Si se cambia lo que se guarda por sesión, subir `v` en `_transcripto` para que se relea.
  Desde cualquier pestaña: chip 🤖 en la franja de arriba («3 trabajando · 1 te espera · 22 abiertas», ámbar si alguna
  te espera; `cl_res` en cada lectura) que abre la Máquina directo en las sesiones; la sección va justo debajo de los
  anillos. OJO: la clase de la sección en modo detallado es `detallada`, NO `det` (panel.html ya tiene `.det{display:none}`
  y la sección desaparecía en el panel clásico, 4-dic).
  **«✨ Visual»** (tercer modo, 4-dic, pedido del usuario: «más visual, un resumen más digerible, generado con Claude por
  botón, con sonido cada uno y animación»): mosaico de una tarjeta por sesión con emoji, título corto, anillo de avance,
  estado («te espera» ámbar), resumen de 1-2 frases, ✓ logros, «Sigue: …» y «🙋 lo que necesita de ti». Lo escribe
  **Haiku SOLO al oprimir «✨ Generar / Actualizar con Claude»** (`POST /api/v2/maquina/visual`; «↻ Todas» rehace todas):
  `maquina.visual_generar` lanza `claude -p --model haiku --tools ""` sin MCP, 4 a la vez, con cwd
  `datos/maquina/_visual_claude` (así esos procesos no salen como sesiones), y solo para las sesiones cuya «firma»
  (horas de lo último dicho/pensado/pedido/cierre + plan + estado) cambió. Medido: 22 sesiones en ~45 s, ~8 s cada una.
  Guarda en `datos/maquina/maquina_visual.json`; `GET /api/v2/maquina/visual` da el avance (la vista pregunta cada 1 s
  mientras genera). Cada resumen que llega gira y suelta chispas con una campanita (WebAudio en el navegador, escala
  pentatónica que sube; acorde al final; 🔊/🔇 en la barra, `localStorage.mqVisSon`). El estado vivo (trabajando / te espera)
  manda sobre lo que dijo Haiku; «● novedades» = la sesión cambió desde su resumen.
  **⏱ Auto cada 2 min** (4-dic, el usuario: «pongamos cada 2 minutos y mañana medimos cuánto de la semana se gasta»):
  botón en la barra (encendido por defecto, `localStorage.mqVisAuto`, cuenta regresiva m:ss). Solo corre con la vista Visual
  en pantalla (`document.hidden` falso), sin otra tanda en curso, 2 min después de la última; manda `{auto: true}` y
  resume SOLO las sesiones que cambiaron; las ocultas nunca gastan (salvo «↻ Todas»). Cada resumen anota su gasto en
  `datos/maquina/visual_uso.jsonl` (`t, id, auto, ent, cache_l, cache_e, sal, usd`; fuera de git). Medido: ~12 mil
  tokens por sesión (~8,6 mil escritura de caché + 3 mil lectura + 0,2-1 mil de salida), ~0,0025 USD a precio de lista.
  **🔈 Escuchar** (4-dic, el usuario: «un audio con el resumen y si espera algo de nosotros que lo diga… voz gratis de
  Windows o Google, sin ElevenLabs»): botón en cada tarjeta Visual (`hablaVis`); lee título, estado, resumen, avance,
  logros, lo que sigue y «Ojo, te necesita: …» (la pregunta viva del cierre manda sobre `te_necesita` de Haiku) o «No espera
  nada de ti». Voz = `speechSynthesis` del navegador, cero créditos: `vozEs()` prefiere «Natural/Online» (Edge), luego
  Google (Chrome/Android), luego es-MX (Raúl/Sabina de Windows). Segundo clic o ⏹ = parar; la tarjeta que habla brilla.
  **Ocultar sesiones** (4-dic, pedido del usuario): 🙈 en cada tarjeta (los tres modos) y **«🧹 Limpiar N»** = oculta de golpe
  las que no tienen nada pendiente tuyo (no trabajan, sin pregunta en su cierre, sin trabajos lanzados ni pasos a medias).
  NO las cierra: `POST /api/v2/maquina/ocultar` guarda `{id: hora de su última actividad}` en
  `datos/maquina/maquina_ocultas.json`; si la sesión trabaja o escribe algo después, vuelve a salir sola
  (`_ocultas_aplicar`). «👁 N ocultas» las enseña atenuadas para regresarlas; el chip 🤖 de arriba no las cuenta.
- **Procesos activos (clic en CPU, GPU, RAM o VRAM)** (4-dic, pedido del usuario: «por qué Windows y lo demás tiene
  35 %»): panel lateral con TODO lo que suma, ordenable por CPU/GPU/RAM: trabajos y servicios de la fábrica, sesiones de
  Claude, programas (nombre amable + qué hacen: Defender, telemetría CompatTelRunner, Acronis…), lo de Windows (Sistema,
  Compresión de memoria), «Interrupciones y DPC» y «Procesos cortos y sin atribuir» (los que nacen y mueren entre dos
  lecturas). Notas: RAM ≥ 85 % (Windows comprime y pagina = CPU en modo núcleo) y el % de modo núcleo. Lo medido el
  4-dic: 34 % de la CPU en modo núcleo con la RAM al 92-94 %; compresión de memoria ~7 %, telemetría ~5 %.
- **⚡ Darle prioridad / ⏸ Pausar / ▶ Seguir** (4-dic, mismo pedido: «destinar todo el CPU o GPU a una tarea») en cada
  tarjeta de trabajo y en el panel de procesos (`POST /api/v2/maquina/accion`, solo sobre trabajos de la fábrica).
  Prioridad: el elegido sube a «arriba de lo normal» y los demás TRABAJOS bajan a «abajo de lo normal» (panel, servicios,
  sesiones y programas no se tocan); se quita sola al terminar y cada proceso vuelve a la clase que tenía
  (`cache_escenas` ya corre abajo de lo normal). Pausa: suspende el árbol del trabajo (no gasta CPU/GPU; sigue ocupando
  RAM/VRAM y, si tenía el turno de GPU, los que esperan siguen esperando); se guarda en `datos/maquina/pausados.json`,
  así que sobrevive a un reinicio del panel. La GPU no tiene prioridades: para dársela toda a una tarea, pausar las otras.
  Ojo: repartir la CPU no suma tiempo total (el trabajo es el mismo; con prioridad uno acaba antes y los demás después);
  lo que sí frena a todos es la RAM o la VRAM llenas.
- **🔊 Sonidos** (4-dic, pedido del usuario: «saber por el oído cuánto se trabaja y cuánto se ha terminado»): por las
  BOCINAS DE LA PC, desde el monitor del panel (suenan aunque la vista esté cerrada). `nucleo/maquina_sonidos.py` los
  sintetiza con numpy (sin archivos de fuera; caché en `datos/maquina/sonidos/`) y los toca en fila con winsound:
  inicio CPU (dos golpes de marimba), inicio GPU (barrido grave que sube + campanita), fin CPU (campanas do-mi-sol),
  fin GPU (arpegio con destello) y «todo listo» (arpegio lento) cuando no queda ningún trabajo, turno ni espera. El
  inicio suena a los 4 s de vida (los de un instante no) y sube 2 semitonos por cada trabajo que ya corría; el fin baja
  según los que quedan y solo si duró ≥ 8 s; un trabajo que ya corría al abrir el panel no suena. Botón «🔊 Sonidos /
  🔇 Sin sonidos» y «♪ Probar» junto al titular (`datos/maquina/sonidos.json`); lo que sonó queda en `sonidos.log`.
- **🪙 Tarjeta «Límite 5 h / tokens»** (4-dic, pedido del usuario: el uso de Claude importa más que su CPU): 5.º medidor
  de la fila de arriba. Un hilo aparte (`maquina-tokens`) lee de TODOS los historiales de `~/.claude/projects/` (con
  `subagents/`) solo el `usage` de cada respuesta, el modelo, su id y la hora (regex sobre bytes, sin el texto) y guarda
  los tokens por minuto 8 días en `nucleo/datos/maquina/tokens_estado.json` (la 1.ª lectura, ~4 GB, tarda unos minutos).
  Muestra tokens/min, por hora, hoy, los escritos por hora y barras de la última hora.
  **El % del plan no se puede leer solo** (el panel no tiene la API de uso y no se tocan credenciales): manda la última
  LECTURA REAL en `nucleo/datos/maquina/limites.json` + lo gastado desde entonces, con peso ≈ costo (entrada 1, caché
  escrita 1.25, caché leída 0.1, salida 5; Sonnet ×0.6, Haiku ×0.2) y calibrado con esa misma lectura (% ÷ peso de lo
  que va de la ventana). El 4-dic, a los 10 min, estimó 16 % y la lectura real fue 16 %. Ritmo: 5 h con la última media
  hora; semana con las últimas 24 h («⚠ la semana se agota ≈ …» si no alcanza al reinicio). Tras el reinicio de 5 h
  abre la ventana nueva con el primer token. Lecturas reales: cualquier sesión que llame a `get_usage` →
  `python nucleo/limites_claude.py --anotar <5h%> <semanal%> <reinicio 5h ISO> <reinicio semanal ISO>`;
  `fab.py buenosdias --uso …` anota también; y la status line de `claude` en terminal (`~/.claude/settings.json` →
  `statusLine`, recibe `rate_limits`) anota sola. La app de escritorio no corre la status line. Solo cuenta lo de esta PC
  (lo del celular o claude.ai entra en la calibración de la siguiente lectura).

## Pestaña «Canales» (8-oct-2026)
El panel de estadísticas (`nucleo/estadisticas.py` + plantilla `nucleo/estadisticas.html`) vive dentro del panel como tercera pestaña: un `<iframe>` a `/canales`, que arma la misma plantilla con los datos de `canales/metricas/panel/<alias>.json` y los proyectos en producción. `python fab.py estadisticas` sigue generando la copia suelta (`canales/metricas/panel_canales.html`), sin botones que escriban.
- **¿Qué canal se queda sin video?** (arriba): una fila por canal con sus videos programados sobre una línea de tiempo (14/30/60 días) y la fecha del primer hueco del ciclo sin video = último programado (o último público) + ciclo. Urgente ≤ 3 días, pronto ≤ 7. Filtros por urgencia y por canal (las fichas de arriba), orden, y clic en la fila para el detalle: programados, último publicado, siguientes huecos libres, privados sin fecha y proyectos en producción. Cálculo: `estadisticas.calendario()`; en consola, `python fab.py canales`. Además de la lectura de YouTube, cuenta lo
  registrado en `canales/<alias>.json` → `publicados` con `programado`/`publicado` (13-oct-2026: con la cuota agotada tras una
  subida, el video recién programado no salía). Se actualiza al empezar y al terminar cada video (regla global del 13-oct).
- **Ciclo editable** (− / +): `POST /api/canales/ciclo` guarda `horario.ciclo_dias` en `canales/<alias>.json`. Solo mueve el pronóstico; el freno de publicación sigue siendo `separacion_min_horas` (`youtube.comprobar_separacion`).
- **«↻ Actualizar datos»**: `POST /api/canales/actualizar` lanza `estadisticas.actualizar_seguro` de todos los canales en un hilo (4 a la vez, solo lectura); la página consulta `/api/canales/progreso` y se recarga sola. Un canal que falle sale en rojo junto al botón y conserva sus datos anteriores.
- El marco copia el tema del panel (`localStorage.t`) y su paleta (`html.emb` en la plantilla) y ajusta su alto solo. Tras tocar `panel.py` o `estadisticas.py` hay que reiniciar el panel; la plantilla `.html` se lee en cada carga.
- **Canal suspendido (21-oct-2026, Edsonxn):** `"suspendido": {"desde", "nota"}` en `canales/<alias>.json` lo saca de esta pestaña, de `python fab.py canales [--actualizar]` y del «buenos días» (`estadisticas.alias_conocidos()`; con `con_suspendidos=True` sale igual, y el color de los demás no cambia). En la pestaña de proyectos, sus videos nacen ocultos (`panel.canales_suspendidos()`; «👁 mostrar» guarda `"oculto": false`) y el canal desaparece del desplegable salvo con el filtro «Ocultos». Reactivar = borrar la clave y reiniciar el panel.

## Motor SECUENCIA en el panel (6-oct-2026)
Los videos con `MOTOR = "secuencia"` (clips e imágenes de Google Flow; `docs/estilo_secuencia_flow.md`) no tienen etapa
«Escenas» ni vista previa del motor; en su lugar muestran **Beats**, **Prompts** y **Flow**, y un bloque con el avance de Flow:
recibidos/total, cuántos clips e imágenes faltan, ritmo por minuto y hora estimada de término (calculada con las horas de
llegada de los archivos de `medios/` en los últimos 15 min; «en pausa» si no llega nada en 4 min). Al abrir la tarjeta sale
un recuadro por beat con su miniatura (`/api/medio_mini`, guardadas en `previews/_minis/`), su segundo y su frase; borde ámbar
= beat de video. Código: `secuencia_info` y `medio_mini` en `panel.py`, `secHTML` en `panel.html`. Canal de un video nuevo:
`videos/<v>/panel.json` con `{"canal": "<alias>"}` (alias dados de alta en `CANALES_PANEL`).

**Render en vivo del motor SECUENCIA (17-oct-2026).** `secuencia.video` dibuja de una sola pasada en `salida/video_sin_audio.mp4`
(o `salida/tramo_A_B.mp4` con `--tramo`) y no escribe `segmentos/`, así que el avance sale de **`salida/progreso_render.json`**,
que reescribe cada ~2 s (atómico): `pid`, `inicio`, `ahora`, `fps`, `f0`/`f1`/`frame` (cuadros), `tramo`, `beat`/`beat_i`/`nbeats`
y `estado` = `dibujando` → `codificando` (cierra el mp4) → `ambiente` (solo el video completo) → `listo`, o `error` (+ `error`)
si se corta. Las vistas previas con `--salida` no lo tocan. El panel lo toma por vivo si su `pid` sigue entre los python o se
reescribió hace < 15 s (sirve también lanzado sin `fab.py`) y pinta la misma tarjeta «Render en vivo»: barra «m:ss/m:ss de video ·
%», faltan/hora de término (cuadros por segundo de reloj medidos desde el arranque), ritmo, beat en curso, tramo, MB en disco y una fila
por escena del timeline (sin «▶ Ver fluida»: cada cuadrito son 3 s de video). La etapa «Render» pasa a «en curso» con ese detalle
aunque exista un MASTER previo. Código: `progreso_secuencia` e `info_render_secuencia` en `panel.py`, `renderHTML` (rama `sec`) en
`panel.html`. Probado con `agotado_cortisol --tramo 0-10` y `0-40` (ETA estable a ±5 s).

**Render en PARALELO en la tarjeta (9-dic-2026).** Con `nucleo/video_paralelo.py` (12 tramos, 4 a la vez) los 4 procesos
escribían el MISMO `progreso_render.json` y se pisaban: la tarjeta enseñaba un tramo de 2:14 («0:19/2:14», «Escena 1/3») con
SU hora de término, como si el render fuera solo eso. Ahora cada tramo escribe en `salida/progreso_tramos/t<de>.json` (variable
`FAB_PROGRESO`, que `secuencia.PROGRESO` respeta; sin ella todo sigue igual, p. ej. un `video --tramo` suelto) y
`video_paralelo.Avance` los SUMA cada 3 s en `progreso_render.json`: los campos de siempre (`frame` = cuadros dibujados en
total, `f0`/`f1` = el video entero) + `paralelo` = {`a_la_vez`, `eta_fin`, `tramos`: [`de`, `a`, `f0`, `f1`, `frame`,
`estado`, `ini_est`, `vel_est`, `fin_est`…]}. La hora de término simula la cola: los tramos vivos acaban a su ritmo medido y
los pendientes entran en el primer hueco al ritmo medio de un proceso + su arranque. `info_render_paralelo` (panel.py) pinta el
video ENTERO: barra con un bloque por tramo (verde = dibujado, rayas = dónde va cada uno, rayitas = cortes), chip «Tramos
listos x/12 · 4 a la vez», todas las escenas (verde solo si TODOS sus cuadros están dibujados, aunque sean de dos tramos;
`parcial` = tiene partes listas sin tramo vivo dentro) con su hora de «lista». Al unir: «uniendo los 12 tramos en el mp4…».
Un panel arrancado antes de este cambio (sin `info_render_paralelo`) enseña la suma como una barra corrida desde el inicio
(porcentaje y hora bien, escenas aproximadas) hasta que se reinicie. Probado con una simulación de 12 tramos (4 listos, 4 vivos).
**«Efectos» del motor SECUENCIA** = `audio/fx.wav` (`fab.py <v> fx`, SFX de `PISTAS` de `efectos.py`): listo si existe (con el nº
de `sfx/*.mp3`), «atención» si `efectos.py` es más nuevo que `fx.wav` y que el MASTER, pendiente si `efectos.py` tiene `PISTAS` y
no hay `fx.wav`, y «no aplica» si sus `PISTAS` están vacías (los ejemplos comentados no cuentan). Los Plastitube viejos con
`audio/sfx.wav` siguen como antes. `fab.py <v> fx` corriendo marca «Efectos» en curso. Cambió `panel.py`: el panel lo toma
cuando el usuario lo reinicie (nunca lo reinicia Claude).

## Vista «Montaje» (motor SECUENCIA YT, 13-oct-2026)
Los videos con `ESTILO_VISUAL = "secuencia_yt"` (clips de gameplay con yt-dlp) no muestran «Prompts» y la etapa `flow` se
llama **Clips** («clips de yt-dlp bajados»). Botón **🎞 Montaje** en la tarjeta: monitor + línea de tiempo con un bloque por
beat (ancho = duración, miniatura del clip, rayado = aún no baja). Reproduce cada clip de `medios/` en su beat (misma
velocidad que `secuencia.vel_clip`) con la voz de `voz/final/<key>.wav` encima, y se refresca cada 5 s: los huecos se llenan
solos mientras corre `bajar`. Clic en un bloque = saltar; espacio = play/pausa; ← → = beat; «saltar huecos». Es un borrador
del navegador (sin transiciones ni música). Solo lectura. Código: `montaje`, `servir_montaje`, `_servir_rango` en
`panel.py` (`/api/montaje?video=`, `/montaje/<v>/clip/<scene-id>`, `/montaje/<v>/voz/<key>.wav`, `/montaje/<v>/fx/<archivo>`);
`mj*` en `panel.html`.
**REGLA (el usuario, 20-oct-2026): el Montaje vale para TODO video del motor SECUENCIA (también Flow: imágenes `.jpg` y clips `.mp4`),
no solo SECUENCIA YT.** Mientras se generan las imágenes, cada lote se baja a `medios/` en cuanto sale para que el usuario vea el
montaje actual, y los clips se generan en la misma tanda (no al final). El botón dice «medios» en los videos Flow.
**Clic en las casillas Voz / Selección (19-oct-2026):** despliega las mismas barritas por escena que el «en vivo» aunque la etapa no esté
corriendo (`/api/detalle_voz?video=&etapa=voz|seleccion`, `detalle_voz` en `panel.py`; ✕ cerrar; se refresca cada 4 s). El «en vivo»
solo aparece si la etapa se lanzó con `fab.py <v> <etapa>` (un `python -m tts_gen` suelto no lo ve el panel).
**Música en el Montaje (19-oct-2026):** casilla «música»: `audio/musica.wav` en una pista sincronizada con la línea de tiempo, a
volumen 0,45 bajo la voz; el panel la sirve como `previews/montaje_musica.m4a` (`/montaje/<v>/musica/musica.m4a`, se rehace sola si
cambia la música). `parsear_guion` entiende ya `VOZ = dict(...)` (antes suponía 4 tomas por frase con ElevenLabs).
**Capa de efectos (13-oct-2026):** `python fab.py <v> fx montaje` exporta `previews/montaje_fx.json` y un mp4 de 960 px por
tramo con motion graphics o videos encima (`previews/montaje_fx/`, con el audio de efectos, p. ej. el código del patrocinio).
El monitor pone los apoyos PNG encima del clip en su momento (marcas doradas arriba en la línea de tiempo) y, dentro de un
tramo (marca morada abajo), el mp4 compuesto. Casillas **«efectos»** y **«subtítulos»** (esta se recuerda en el navegador).
Un beat cuyo medio es imagen (captura de la web del patrocinador) se muestra fijo. Si `efectos.py` cambió después de
exportar, la cabecera lo avisa. Pendiente: «cambiar clip» desde el bloque (= `bajar N --q`).
**REGLA (el usuario, 19-oct-2026): en TODO video SECUENCIA YT (Warcraft, Tamriel, Runa Caída, Crónicas del gaming) el Montaje
enseña SIEMPRE los motion graphics, pegatinas, fichas, imágenes y pantallas, como en Warcraft.** Desde ese día `python fab.py <v> fx`
exporta también la capa del Montaje (antes había que acordarse de `fx montaje`, y en Runa Caída y `tes_misiones_daedricas` nunca se
hizo: su Montaje solo enseñaba clips). Solo rehace los tramos que cambiaron; la firma incluye TODOS los kits `nucleo/mg_*.py`
(antes solo mg_wow/mg_tes: cambiar mg_er no rehacía nada). Tras editar `efectos.py`, volver a correr `fx` (o `fx montaje`).
`fx --sin-montaje` se lo salta. Necesita los clips de `medios/` (va después de `bajar`).
**Montaje por partes (el usuario, 26-oct-2026: «no veo los efectos» con la exportación de 50 min a medias):** `fx montaje` reescribe
`montaje_fx.json` tras CADA tramo pintado (el panel enseña lo que ya está; cerrar y abrir el 🎞 Montaje para recargar) y cada tramo
lleva una firma de SU contenido en `previews/montaje_fx/_firmas.json` (los FX que pisa con los parámetros de sus fn y sus clips;
`secuencia_fx._sig`), no la fecha de `efectos.py`/kits: antes, tocar una pegatina rehacía los ~200 tramos de un video largo.
Un cambio en una función auxiliar de un kit (p. ej. `_base` de mg_wow) NO se detecta: `fx montaje --forzar` si hace falta.

## Montaje de los videos dibujados por código (20-oct-2026)
El usuario: «la vista previa muchas veces tarda mucho en cargar y no se ve bien; la del montaje de Warcraft y Tamriel sí me gusta:
aplícalo a videos como el de Jalpa». Todo video que NO es motor secuencia y tiene `timeline.json` muestra **🎞 Montaje (n/m
escenas)** en la tarjeta (la vista previa queda como «🔍 Vista previa cuadro a cuadro»: es la que guarda escenas fluidas para el
render). Cada escena de `timeline.json` es un bloque que se reproduce fluido con, por orden: su escena fluida
(`previews/escena_<id>.mp4`, borde verde) o el borrador de **`python fab.py <v> montaje`** (`nucleo/montaje_codigo.py`:
`previews/montaje/<id>.mp4` 640x360 a 12 fps, mudo, `FAB_SS=1`, + `<id>.jpg` y `info.json` con la firma de `cache_escenas`); si
ambos existen gana el más nuevo. Borde ámbar = el código cambió desde que se dibujó (se sigue viendo lo viejo); rayado = sin dibujar;
punteado gris = escena de `ESCENAS` del guion sin voz todavía (duración estimada a 2,7 palabras/s). Audio: `audio/final.wav` (la
mezcla real) si es posterior a `timeline.json` (`previews/montaje_mezcla.m4a`), si no voz por frase + música. Botón **🖌 Dibujar lo
que falta** = lanza `fab.py <v> montaje` con prioridad baja (log en `previews/montaje/_montaje.log`, avance en `progreso.json`);
no a la vez que la voz o el render. Opciones: `montaje <ids…>`, `--todo`, `--fps`, `--ancho`, `--procs`. Código: `montaje_codigo`,
`_escenas_montaje`, `montaje_resumen`, `montaje_dibujar` en `panel.py` (`/montaje/<v>/esc/<archivo>`, `/montaje/<v>/fl/<archivo>`).

## Vista «En vivo» del agente (`/v2/vivo`, 30-oct-2026)

Lo que el agente hace, animado: `http://127.0.0.1:8765/v2/vivo` (la sesión más reciente con video), `/v2/vivo?video=<v>` (la sesión que produjo ese video más recientemente, aunque el corte a 180 mil abra otra) o `/v2/vivo?sesion=<id>`. Se entra con **🤖 En vivo** en la barra del lienzo o en la tarjeta de cada video. Funciona igual por el panel remoto y en el celular (el atajo `/vivo` entra en vigor al reiniciar la puerta; `/v2/vivo` ya sirve).

- **Datos:** `nucleo/agente_vivo.py` lee solo los bytes nuevos de `~/.claude/projects/C--FabricaAnimaciones/<sesion>.jsonl`: no gasta tokens ni toca al agente. Se ven las acciones, no el razonamiento. Los ayudantes se leen de `<sesion>/subagents/agent-*.jsonl`, igual de incremental (los 12 más recientes de las últimas 6 h, solo sus últimos 8 MB). Editar `agente_vivo.py` o `panel_vivo.html` no exige reiniciar el panel.
- **Qué enseña:** barra de etapas y render real (del estado del panel), taller con robot que camina a la estación (Guion, Voz, Sonido, Imágenes, Clips, Animación, Render, Revisión, Subida) y un monitor: imagen con lupa, código tecleándose con +/−, terminal, navegador con captura, burbujas, plan. El título de cada comando es su `description`: escribirla en español.
- **Repetición:** al abrir reproduce solo las últimas 3 acciones y se queda en la última esperando lo nuevo. La casilla **🔁 Repetir** (apagada por defecto, el usuario, 30-oct; se recuerda en ese navegador) la vuelve bucle: sin novedades en 9 s las repite. Al llegar una acción nueva corta y salta a lo de ahora (salvo 20 s después de elegir un momento en la línea de tiempo). Pestaña oculta = no pide datos.
- **Robot (30-oct):** cada acción tiene su pose y utilería (`POSES` en `panel_vivo.html`; `accionDe()` elige por tipo y estación): pinta con boina en caballete (imágenes), graba con cascos y micrófono (voz), hace de DJ (sonido), da la claqueta (clips), programa en laptop, escribe el guion con pluma, corre en una rueda de hámster (render), revisa con lupa y gorro de detective, lanza el video en un cohete a la nube (subida), lee, busca con linterna, surfea (navegador), se tapa los ojos (privado), festeja (cierre), se pone triste si un comando falla y se duerme con gorro si no hay nada. Al estar al día sigue en el proceso que corra (`etapa_actual`). Cada acción dura al menos 1,5 s para que no solo camine. Tocarlo hace una gracia al azar.
- **Solo la estación real (30-oct):** el robot pisa una estación únicamente si la acción trabaja ahí (`estacionDe()`); sin estación o en reposo vuelve al **Descanso** (rincón a la izquierda) y ninguna se ilumina. `agente_vivo.py` juzga lo que el comando EJECUTA, no las palabras que nombra (ignora heredocs y `python -c`), más la `description` si empieza por bajar/buscar audio o clips; Animación es solo código de animación (`_ANIMACION`), los scripts auxiliares no tienen estación. Los 1,5 s de cada acción cuentan ya en su sitio (tope de 3 s si camina lento). Subida solo con subidas reales: `yt subir/aplicar/publicar`, `pagina.py programar`, y Studio solo en `/videos/upload` o con una acción de edición (`_estacion_navegador`); las consultas de YouTube no tienen estación.
- **Investigación en vivo (30-oct):** `WebSearch` y `WebFetch` son eventos `busqueda` (texto, resultados) y `pagina` (sitio, título, extracto), todo por `tapar()`. La API añade `ayudantes` (id, tipo, descripción, activo, última acción, `accion`, contadores; activo = archivo escrito hace menos de `ACTIVA_S`), `equipo` (todos los ayudantes con acciones, para el selector) y `web`. Si lo hace el principal, pose `libros`; si lo hace un ayudante, lo enseña su mini. Las cifras dicen «N búsquedas · N páginas · N ayudantes trabajando». Hay líneas `api-request-blob` sin hora: se ignoran.
- **Mini robots (30-oct):** cada mini existe solo si hay trabajo real detrás; lo que hacen entre ellos es teatro y el rótulo dice lo real («Esperando la investigación»). Tipos (`TM` en `panel_vivo.html`): investigador, explorador, obrero, inspector (por las herramientas y la descripción del ayudante, `_Ayudante.tipo`), rodador, cantor, pintor (por `etapa_actual`) y cargador (comandos `run_in_background`, también render/voz/Flow). Máximo 4, 2 en celular, y «+N». Escenas (`pasaEscena`): preguntar, discutir y pelea (máx. una por minuto, nunca con trabajo real pendiente), avión de papel por página, entrega y choque de manos al terminar, rollo revisado con lupa, prisa ante el Rodador, susto al fallar, porra al cerrar tramo, pisotón y siesta. Un ayudante ya terminado solo reaparece en la repetición, mientras suenan sus eventos. Sonido en `M`: bajo y cada uno con su tono; si suena el principal, baja más. Probar: `Taller.sync(lista,etapa)`, `Taller.escena(tipo,mini)` y `Taller.pinta(t,dt)`. Límite: un comando de fondo sin aviso de fin se da por muerto a las 3 h o si la sesión lleva 30 min sin escribir.
- **Sonido:** casilla **🔊 Sonido**, apagada por defecto y recordada en cada navegador. Todo se sintetiza con Web Audio (`Son`, recetas en `R`): sin archivos ni APIs. `Son.medir("pintar")` da pico y duración sin que suene. Si la casilla ya venía marcada, el navegador exige un toque antes de sonar.
- **Seguridad:** todo texto pasa por `tapar()` (claves, tokens, correos, URL firmadas) y los archivos de `SENSIBLE` (`canales/tokens`, `client_secret`, `.env`, `panel_remoto.json`…) salen como «🔒 privado», sin contenido. Las capturas del navegador NO se tapan: pueden enseñar lo que había en pantalla (Studio, correo); por el remoto siguen detrás de la clave.
- **Caché:** imágenes reducidas a 960 px en `%TEMP%ab_vivo\<sesion>` (máx. 200 por sesión; se borran a los 3 días).
- **Prueba:** `python nucleo/agente_vivo.py [sesion]`.
- **De quién es una sesión (30-oct):** solo cuenta lo que produce (`_videos_producidos`, `Sesion.video`): Write/Edit dentro de `videos/<v>/`, también de sus ayudantes, y `fab.py <v> <etapa>` de producción, `fab.py nuevo` y `yt subir`; si aún no produjo nada, el título que nombra al video. Leer, buscar, mencionarlo, `estado`, `continuar`, `verificar` y `comprobar` no cuentan. Sin video propio (panel, núcleo) la sesión sale como chip con su título. Con varias del mismo video se sigue a la que lo produjo más recientemente, sin mezclar; el subtítulo de la cabecera dice de qué sesión viene lo que se ve. Las sesiones aparte que lanza un video no son minis: tienen su propio transcrito y su propio chip.
- **Trabajo de los minis en vivo (30-oct):** cada acción de un ayudante va a su propia línea (`_Ayudante.eventos`, `MAX_EV_AYUD`), aparte de la del principal: uno que hace cientos no echa a nadie. Al abrir se mandan las últimas `PRIMERA` del principal y `PRIMERA_AYUD` de cada uno, intercaladas por `seq`; la página también poda por origen (`podar()`). Salen en el monitor con las mismas pantallas (búsqueda, página, código, comando, imagen, navegador), su color, un distintivo con su nombre y una flecha sobre su mini. En vivo manda el principal; si espera, `proximoVivo()` enseña solo a los ayudantes activos. Selector **Todos / Principal / cada mini** sobre el historial: filtra historial, línea, cifras y monitor; el principal sigue moviéndose en el taller aunque el monitor no lo enseñe.
- **Kit de variantes por acción (1-nov-2026, el usuario: «se repite mucho lo mismo… un kit muy amplio de animaciones para cada acción, que den risa»):** `nucleo/panel_vivo_poses.js` (servido en `/v2/vivo/poses.js`, se carga antes de `extras.js`) añade 84 poses a 24 acciones de trabajo con `pon("<acción>", {nombre(T,s){…}})` → `POSES["<acción>_<nombre>"]`. Ejemplos: correr comando = palanca, rueda de hámster, patada a la máquina expendedora, detonador, microondas, manivela con cinta perforada; leer = pergamino que se va rodando, periódico para espiar, «no veo», tableta, libro al revés; programar = modo hacker, pulpo con 4 brazos más, un solo dedo, concertista, torre de bloques que se cae; fallo = cáscara de plátano, nube de lluvia propia, berrinche, cortocircuito; también buscar, investigar, navegar, revisar imagen, pintar, grabar, mezclar, clips, render, esperar render, subir, explicar, te escucha, paso listo, tramo listo, privado, ayudante, pensar y dormir. `variaDe()` en `panel_vivo.html` las baraja sin repetir hasta agotar la bolsa de cada acción (la pose original entra en la bolsa) y, si la acción dura, cambia cada 9 s (`ROTA_MS`, con su propio reloj `A.vT`); los robots de otras sesiones también barajan (`R.v`). **El letrero y el sonido siguen siendo los de la acción real**: solo cambia el teatro. La tabla se llama `KIT_V` porque `VARIAS` ya era la lista de gracias al tocar al robot. Probar una: en la consola, `Taller.prueba("boton_hamster")` (fija esa pose; `Taller.prueba()` la suelta); `Taller.estado().pose` dice cuál se ve. Reglas al añadir: utilería entre x −60 y +84, nada por encima de y −72 salvo lo que vuela (ahí va el letrero), texto con `em()` (sale derecho aunque el robot mire a la izquierda; `letra()` dentro de la pose se refleja), colores claros para lo que va sobre el muro oscuro, y nada de `gorro` salvo que el chiste lo pida (tapa el uniforme del canal).
- **Avance de tareas largas (3-nov-2026, el usuario: «que se vea bien cuánto lleva y cuánto le falta»):** `nucleo/panel_vivo_avance.js` (servido en `/v2/vivo/avance.js`, después de `extras.js`) pinta una tarjeta arriba a la derecha del lienzo (en el edificio, junto a la columna de zoom) cuando la etapa en curso del video trae avance real (`r.proyecto.etapas`: render, voz, selección…): % que lleva, % que falta, barra y el tiempo restante del detalle. Cada tarea toma al azar UNA de 15 animaciones (torre, pared, tren, tanque, pizza, puente, cohete, carrera, planta, rompecabezas, cerca, montaña, dominó, camión, reloj de arena; nunca la misma dos veces seguidas, la misma al recargar): lo hecho construido, lo que falta como hueco punteado. Al acabar, «¡Listo!» con destellos; si se corta, «Se detuvo». El % se suaviza porque el panel lo recalcula cada ~20 s. Probar: `Avance.prueba(i|"nombre", p)` en la consola; sin `p` recorre 0→100 % en 14 s.
- **Muñeco de trapo, tipo Euphoria (3-nov-2026, el usuario: «que se caigan los robots a veces y la cámara los enfoque… que se tomen de las manos o pies»):** `nucleo/panel_vivo_ragdoll.js` (servido en `/v2/vivo/ragdoll.js`, después de `avance.js`; solo en el edificio, nunca en `EN_VIDEO`). Cada 30-70 s un robot (Token, un mini o el de otra sesión) pasa a ser un muñeco de Verlet de 7 puntos con músculos (resortes hacia una pose cuya fuerza va de 0 = trapo a 1 = animación): se tropieza, se resbala o se duerme de pie; se agarra de la mano de quien tenga cerca (lo salva o se lo lleva en dominó); otro va y lo jala para levantarlo, o el del suelo le agarra el pie al que pasa; dos que no hacen nada se toman de las manos y bailan. Se levanta en dos tiempos y sigue desde donde quedó. Cámara lenta al caer, onomatopeya («¡PLAF!»), polvo y sonidos (`Son.mini`: uy, plaf, upa, baile). La cámara lo sigue si va siguiendo (🎯); con el director, plano `trapo`/`manos` de prioridad 7 con narrador. Tocar al muñeco lo hace brincar. Es teatro: no toca la acción real. Ganchos en el núcleo: `E.trapo` congela `avanza()`, `Cap.trapo` lo dibuja, `Cap.trapoPaso`, `Cap.foco`, `Cap.toqueTrapo`, `Taller.entidades/mundo/ponX`. Probar: `Trapo.prueba("tropiezo"|"resbalon"|"desmayo"|"cadena"|"domino"|"ayuda"|"pie"|"manos"|"tambalea"|"choque")`, `Trapo.cada(ms_min, ms_max)`, `Trapo.estado()`. Desde el 5-nov-2026 también choca con muebles, cae por trampillas a otro piso y pelea por el equilibrio antes de caer (ver «Muebles, trampillas y motor tipo Euphoria»).
- **Peligros: obstáculos y enemigos todo el tiempo (5-nov-2026, el usuario: «que los monitos se enfrenten a obstáculos todo el tiempo… puentes, acantilados… enemigos que sean pegatinas del video… que se tengan que defender… aleatorio»):** `nucleo/panel_vivo_peligros.js` (`/v2/vivo/peligros.js`, después de `ragdoll.js`). Edificio más ancho (`MUNDO_W` 2400) y pisos más altos (`H=PCH+190*K`, suelo al 0,74) para que quepan los hoyos. Cada piso con su escenografía (`ESC`): Sótano = foso de aceite, Piso 1 = barranco de papeles con puente colgante, Piso 2 = foso de pintura, Piso 3 = grieta de película, Azotea = hueco entre azoteas; la planta baja sin hoyos. Hoyos «puente» (se doblan bajo quien pasa y a veces truenan: el robot cae, trepa y el puente se repone cuando ya no hay nadie dentro) y «brinco» (acantilado: el robot salta con `E.oy`; ~24 % no llega y cae). Cada 4-8 s un obstáculo al azar donde haya robots, con preferencia por los que se ven: cáscara/charco según el piso, barril/bola/rollo que rueda (lo brincan, se lo comen o lo regresan de un golpe), caja/libro/cubeta/maceta que cae del techo (o la esquivan), resorte (sale volando y se da en el techo: «¡BONK!») y ráfaga (vapor, ventilador, viento). Siempre hay hasta 3 enemigos: pegatinas del video en curso (`/api/v2/vivo/mundo` → `piezas`: medios, pegatinas, miniatura_flow, fotos_reales, fotos, imagenes, flow; si no hay, las portadas del canal) con alas, cara enojada y 1-3 vidas; apuntan, embisten y el robot se planta con llave, escoba, chancla, periódico, sartén o martillo: batea, esquiva (la pegatina se estampa en la pared), falla o caen los dos; sin vidas revienta en confeti. El muñeco de trapo ahora admite varias escenas a la vez (la cámara solo sigue una, con 7 s de tregua), hoyos con paredes (`Trapo.ponHoyo`), techo y estados `guardia`, `batea`, `esquiva`, `salta`, `trepa`; API para los peligros: `Trapo.golpe`, `Trapo.salta`, `Trapo.guardia`. Ganchos nuevos en el núcleo: `Cap.sobre(k,p,t,dt)` (se dibuja por piso encima de los robots) y `mundo()` con `PCH`, `H`, `pisoY(p)`, `visto(x,y)`. Sonidos nuevos en `Son.mini`: zas, bonk, boing, grr, crack, rueda, pop. Probar: `Peligros.prueba("resbala"|"rueda"|"cae"|"resorte"|"viento"|"puente"|"brinco"|"enemigo")`, `Peligros.cada(ms_min, ms_max)`, `Peligros.estado()`.
  - **Probado y ajustado (5-nov-2026, sesión de relevo):** en Chrome sin ventana con Playwright (el panel integrado oculto no anima: `requestAnimationFrame` se para), a 1280x720, a 390x844 y con el director; sin errores de página. Arreglos: (1) `tramo` se declaraba `(x0,x1,y0,y1)` y se llamaba `(x0,y0,x1,y1)`: cada puente se pintaba como una tabla diagonal que cruzaba dos pisos; (2) el reflejo «aletea» del muñeco jalaba las manos a un punto fuera del alcance del brazo (32 sobre el pecho, brazo de 21) y el robot salía volando solo en vez de caer al hoyo: ahora las manos van a ≤ 18 del pecho; (3) `lanzado()` soltaba `e.G` antes de guardarlo y el bateo daba `null.vivo` / `null.recibe`; `carga` sin guardia vuelve a `ronda`; (4) `ponX` ignora `W` = 0 o NaN (antes dejaba a Token en NaN si se llamaba con el lienzo sin medir) y `Peligros.prueba` lo avisa; (5) `prueba("puente"|"brinco")` lleva a un robot libre al piso que tenga ese hoyo si no hay nadie ahí; (6) lo que dice Token en una escena va por encima de su letrero (`dice` en `panel_vivo_ragdoll.js`); (7) la pegatina bateada vuela menos (320-500) para reventar dentro del cuadro. Guardia: la más larga medida, ~4 s (el «¿Ya se fue?» de los 7 s funciona). Frecuencia: obstáculos cada 4-8 s, enemigos cada 7-14 s (máximo 3) y 4,5 s de calma por robot tras cada tumbo (`CALMA_MS`) para que se le vea trabajar. Director: planos de 2,5-20 s, sin saltos de cámara. Hoja de capturas (fuera de git): `previews/robotaller_peligros.jpg`. Para probar sin la ventana: un script de Playwright con `channel="chrome"` y `headless=True` que llame a `Peligros.prueba` y fije `Taller.Cam` sobre el hoyo.
  - **Muebles, trampillas y motor tipo Euphoria (5-nov-2026, el usuario: «pon más muebles y cosas donde el ragdoll se golpee… formas de caer a otros pisos» y «un motor tipo Euphoria… que busquen balancearse cuando se mueven o son golpeados»).** **Muebles** (`MUE` en `panel_vivo_peligros.js`, fracciones del ancho, nunca encima de estaciones, hoyos, escalera ni elevador): mesas con cosas encima, estante con libros, cajas apiladas, rampas, tubos (sueltan vapor), andamio y lámparas colgantes; `dib:false` = solo colisionador de lo que ya pinta el HTML (tubo bajo del sótano, sofá que rebota, maquinita, mesa de la azotea); cada piso además tiene la rampa de la escalera (rueda por ella) y su pasamanos, y la azotea su barandal, para agarrarse. Las lámparas de cada cuarto que pinta `muebles()` se registran con `Cap.lampara(p,x,y,e)` y se columpian (péndulo en `pasaMue`). Se los pasa al muñeco `Trapo.ponCols(piso → lista)`: `plat` (un solo sentido, también inclinada), `seg` (cápsula: tubos, patas), `circ` (lámpara, `c.on` la empuja), `caja`, y `f:"asa"` (solo agarre); `choca()` en `fisica()` tras el suelo, salvo en estados con guion (`NOCOL`: camina, baila, trepa, salta); lo que ya tocaba al nacer se ignora hasta que se separa (`rd.ign`). Cae encima de una mesa, una caja o un tubo → se levanta ahí (`soporte()`, `rd.AY`<0) y se baja de un brinco por la orilla. **Trampillas** (`TRAMPA`: pb, p1, p2, p3 y azotea; hoyo `t:"trampa"`): tapa con remaches que se abre bajo el que pasa el 35 % de las veces (`abreTrampa`/`caeTrampa`, nunca se «aguanta»), se cierra a los 4 s sin nadie dentro; en el piso de abajo, la escotilla en el techo y debajo un tubo, una lámpara o una mesa para que rebote; `bajaPiso()` cambia de marco los 7 puntos cuando la cadera pasa `paso+PCH` (`piso--`, `oy`, `Taller.ponX` al piso nuevo, 1,6 s sin techo sobre el hueco) y ahí sigue (probado: planta baja → sótano, «¡CLANG!» contra el tubo, cámara siguiéndolo). **Euphoria**: estado `tambalea` = centro de masa contra `rd.AX` con «capture point» (posición + velocidad·0,2 s); si se sale de la base, paso de recuperación de 170 ms hacia la caída (hasta `bal.max` = 1-4 al azar), torso al revés, brazos abiertos y en molino si va mal, músculos que suben en 1,2 s; si no alcanza o pisa un hoyo, se cae hacia donde iba el peso; si aguanta, «¡Uf, casi!» (medido: ~4 de 7 se salvan). Un golpe leve (|vx| < 380, vy > −300) se aguanta el 60 % (`o.aguanta`, 0 = nunca); el 45 % de los tropiezos empieza tambaleando. Al caer: reflejo `cabeza` (manos al casco) y, el 60 %, se agarra 0,5-1,6 s del mueble, pasamanos o barandal más cercano, o de otro robot de otra escena (`rd.fijo`; cuelga de la lámpara y la columpia). Entre escenas: `cruza()` = choque círculo-círculo de cabeza, pecho y cadera (tambalea o sale volando, «¡CHOCAN!»); `atropella()` = el que vuela contra uno que trabaja lo mete al juego con `golpe({modo:"tambalea"})`. Escenas nuevas: `tambalea` y `choque` (va distraído y se estrella con otro). Sonidos nuevos `paso`, `clac`, `clang`. Costo medido (Playwright, 1280x720): `trapoPaso` mediana 0,2 ms, p95 0,5 ms. **Probar:** `Peligros.prueba("trampa"|"mueble"|"empujon")`, `Trapo.prueba("tambalea"|"choque")`. Pendiente menor: con un solo robot (solo Token) las pruebas dicen a veces «nadie libre» por la calma de 4,5 s entre tumbos; `choque` necesita dos robots en el mismo piso (con «🏢 Toda la fábrica»).
  - **El equilibrio es SIMULACIÓN con controladores, no animación (5-nov-2026, el usuario: «como en GTA IV cuando te acercas a un peatón… no debe ser una animación que sea la misma siempre, tiene que funcionar igual que Euphoria, donde no hay animación sino simulación»).** El cuerpo es el muñeco Verlet de 7 puntos (cabeza, pecho, cadera, 2 manos, 2 pies; masas 3/4/4/0,6/0,6/0,8/0,8, paso fijo 180 Hz, gravedad 820 u/s²); los músculos son resortes hacia METAS (`rd.T`) con fuerza `k` 0-1 (`c = 1 − e^(−42·k·dt)` + amortiguación 0,28·k). No hay poses ni curvas de tiempo en `tambalea`: cada cuadro, (1) **equilibrio**: centro de masa `mx` y su velocidad `vx`; base de apoyo = entre los pies ±3; *capture point* `cap = mx + vx·√(30/820)` (péndulo invertido de altura 30); error = `cap − centro de la base`; (2) **pasos**: si el error sale de la base, el pie más lejano del capture point recibe como meta ese punto (±26 del pie de apoyo), se levanta en proporción a lo que le falta (máx. 9) y se planta al tocar suelo cerca (máx. 500 ms); el pie de apoyo tiene como meta donde ya está; hasta `bal.max` pasos (1-4 al azar; 2-3 en golpes leves, 1-2 en medios); (3) **torso**: la cadera persigue el centro de los pies y pecho y cabeza se inclinan contra el error (`lean = −error/(2,5·base)`); (4) **brazos**: se abren en proporción al error (13 + 5·error) y suben del lado de la velocidad; (5) **agarre**: con error > 0,9, la mano busca el asidero más cercano (mueble `asa`, pasamanos, barandal u otro robot, 30 de alcance) y se apoya (aguanta 1,4× más); (6) **tono muscular**: empieza flojo (0,03, sorpresa) y sube más rápido cuanto peor va (`+dt·(0,5 + 0,9·error)`, tope 0,7); pies 0,85, pie en el aire 0,5, brazos 0,25; (7) **rendirse**: si tras 0,25 s el peso queda más lejos de lo que alcanza un paso (base + 34), o se acabaron los pasos con error > 1,5, o pisa un hoyo → `k = 0` y la inercia lo tira (trapo); recupera si el error < 0,5 y la velocidad < 25 durante 0,25 s. **Protegerse** al caer: las manos van al punto de impacto previsto (`x + v·t` hasta el suelo); con golpes fuertes, a veces las manos al casco. **Golpes graduados** (`lanzaRd`, fuerza `|v| = hypot(vx, 0,7·vy↑)`): < 260 = 90 % lo absorbe el equilibrio; 260-480 = 50 %; ≥ 480 = trapo (la mitad protegiéndose la cabeza). **Disparadores sin cámara** (`foco:false`, `euforia()`): cada 5-11 s, un robot que camina recibe un impulso hacia delante (tropezón, 110-230) que entra a la simulación; un robot que pasa rozando a otro (≤ 16·K·tamaño, mismo piso, de frente) lo empuja el 45 % (y el 40 % de esas veces también se desequilibra él), una vez por pareja cada 15 s; una pegatina enemiga que pasa rozando asusta al robot (1,2 % por cuadro); los choques entre escenas (`cruza`) y contra robots libres (`atropella`) son colisiones con impulso real. **Desde la nota «Cuerpo siempre simulado» de abajo**, caminar y trabajar también son física: la escena nace con el cuerpo vivo y lo devuelve al terminar. Ligero: hasta 6 escenas a la vez (`MAX_ESC`), las fuera de cámara con 2 iteraciones de huesos en vez de 4; medido `trapoPaso` mediana 0,3 ms, p95 0,7 ms. Probar: `Trapo.euforia()` (el siguiente que camine se tropieza), `Trapo.prueba("tambalea"|"choque")`, `Peligros.prueba("empujon"|"trampa"|"mueble"|"enemigo")`. Medido con `Trapo.prueba("tambalea")` (empujón 160-340): se salva ~4 de 7.
  - **Caminan lento (5-nov-2026, el usuario: «a veces corren muy rápido y ni siquiera los alcanzo a ver en cámara… deben moverse lentos al caminar para que se note bien el motor de Euphoria»).** En el edificio todos (Token, minis, robots de otras sesiones y sus minis) caminan a `VEL` = 150 px/s del mundo (`pasoE(dt)` en `panel_vivo.html`), sin acelerar para llegar (antes 1000-2400 px/s, porque la velocidad iba en fracción del ancho y el mundo mide 2400); el mini asustado va a 1,8×. La escalera dura su largo entre `ESC_VEL` = 110 px/s (~2,7 s por tramo). `MAX_MS` en el edificio pasa de 8 s a 25 s: si la acción real cambia antes de que llegue, solo cambia de destino. El muñeco de trapo camina y nace con el mismo impulso (115 u/s ≈ 150 px/s).
  - **Cuerpo siempre simulado, sin animación (5-nov-2026, el usuario: «como Euphoria, donde no hay animación sino simulación»).** Cada robot del edificio (Token, minis, robots de otras sesiones y sus minis) es SIEMPRE el muñeco de 7 puntos, no solo al caerse. (1) **Las poses son metas, no dibujos:** `metaPose(P)` (en `panel_vivo.html`, exportada en `Taller.prim`) convierte lo que devuelve cada pose (`brD`/`brI`, `pies`, `sube`, `dx`, `rota`, `incl`, `sentado`) en las metas de cabeza, pecho, cadera, manos y pies; `figura(P,T,B)` dibuja SIEMPRE desde 7 puntos `B` (torso girado pecho → cadera, cabeza pecho → cabeza, piernas de la cadera al pie, brazos del hombro a la mano, capa/traje/gorros en el marco del torso o de la cabeza); sin `B` usa las metas directas y se ve como antes (videos del canal, `?clasico`, juguetes, robots por encima del límite). Las poses de `panel_vivo_poses.js` no cambian: ya eran manos, pies e inclinación. (2) **El cuerpo vivo** (`Cap.vivo` en `panel_vivo_ragdoll.js`, llamado justo antes de `figura()` en `dibujaRobot`, `dibujaMini` y `dibujaFlota`): Verlet a 180 Hz con gravedad, suelo y músculos hacia esas metas (fuerza `KV`: cabeza 0,32, pecho 0,42, cadera 0,5, manos 0,9, pies 1; resorte amortiguado ζ ≈ 0,5, así se ve la inercia al arrancar, frenar o girar); solo el tronco es rígido (20/14/30-34,5), brazos y piernas estiran hasta 62/30 porque las poses los estiran. (3) **Controladores encima:** al caminar, **pies plantados** (el de apoyo no se mueve de donde pisó; cuando el de atrás queda 5 unidades detrás de la cadera da un paso a cadera + 6 + velocidad·0,1 s, como mucho 20 del otro pie, levantado según lo que le falta, se planta al tocar suelo; la cadera sube 1,4 en cada zancada y el cuerpo se inclina hacia delante); de pie, **equilibrio**: si el *capture point* sale de la base de los pies, paso de recuperación hacia donde cae el peso (sobre todo al frenar), y luego pasitos hasta la postura de la pose (`rec`); con `sentado`, `rota` fuerte o los pies en el aire manda solo la pose. Girarse = espejo del cuerpo sobre la cadera. (4) **Continuidad con las escenas de trapo:** `nace()` adopta el cuerpo vivo (`adopta`: los 7 puntos con su velocidad, ajustados a los huesos del trapo sin meterle velocidad) en vez de la pose de parado, y `termina()` lo devuelve (`devuelve`): tropezar al caminar (`euforia`), roces, empujones y golpes ya no saltan de dibujo a física y de vuelta. (5) **Ligero:** como mucho `MAX_VIVOS` = 8 cuerpos (los visibles primero; uno visible le quita el cuerpo al más viejo fuera de cámara), 2 iteraciones de huesos fuera de cámara en vez de 4, un cuerpo se suelta si deja de pintarse 1,5 s o salta más de 40 unidades (ascensor, teletransporte). **Costo medido** (Playwright, Chrome sin ventana, 1280x720, física de cuerpos vivos + escenas por cuadro, `Trapo.costo()`): solo Token, mediana 0,3 ms y p95 0,8 ms (390x844); con «🏢 Toda la fábrica» (2-5 cuerpos + 2 escenas), mediana 0,6 ms y p95 1,3 ms (antes: 0,3 ms solo las escenas). Probado: pasos alternos al caminar y en la escalera, paso de recuperación al frenar, la capa y la corona siguen al torso, tropiezo de `euforia` que entra a la escena con el cuerpo adoptado, `?clasico` igual que antes, 390x844, sin errores de página. **Consola:** `Trapo.vivos()` (quién tiene cuerpo, modo `anda`/`pie`/`pose`, si da un paso, pasos de recuperación, velocidad), `Trapo.costo()`. Scripts de prueba (fuera de git): `vivo_prueba.py` y `vivo_anda.py` en la carpeta de notas compartidas de la sesión (`playwright_robotaller/`); el «Estreno» tapa el taller en un Chrome nuevo: cerrarlo con `#cine button`.
  - **Patas largas con rodilla (5-nov-2026, el usuario: «los robots con patas más largas, un poquito más altos, para que se note mejor el motor de Euphoria y el balanceo; están muy chaparritos y las piernas casi ni se ven»).** Antes, la cadera a 11 del suelo y unas 4,5 unidades de pierna a la vista; ahora la cadera a 22, la cabeza arriba en ≈ −72 (+18 %), y cabeza y cuerpo del mismo tamaño. **Cómo, sin reescribir las 100+ poses:** las poses y su utilería siguen escritas para el robot de siempre; `alarga()` (en `panel_vivo.html`, `Taller.prim`) pasa sus 7 puntos al robot nuevo: manos y pies crecen `KP` = 1,15 desde el suelo, y el tronco rígido sube además `EXT` = 7 a lo largo del cuerpo (0 con `sentado`: la cadera queda en el asiento). Los que dibujan escalan `atras()`/`frente()` igual (`conUtil`), así la utilería sigue en las manos y en el suelo. **Rodilla:** no es un punto más de la física (siguen 7). Muslo y canilla de 11 se dibujan con IK de 2 huesos (`rodilla()`/`pierna()`), con la rodilla hacia delante, en `figura()` y en el muñeco de trapo; de pie (19,4 < 22) siempre se ve un poco doblada. `sentado` ya no tiene dibujo propio: los pies van al suelo, delante, y la rodilla se dobla sola. **Ajustes:** poses del trapo (PARADO, RODILLAS, AGACHA, JALA, GUARDIA, DUCK, TREPA) con la misma conversión; huesos del trapo pierna 9-22, brazo 7-27, pies 3-30; `tambalea` toma las alturas de PARADO (`YC`/`YP`/`YK`); altura del péndulo del capture point `LCM` ≈ 43 (antes 30), calculada del centro de masa, también en `Cap.vivo`; zancada al caminar: el pie de atrás a 6 detrás → meta cadera + 8 + v·0,08 (máx. 22 del otro pie), mismos 150 px/s; caminar del trapo ±9; letreros de Token 92 → 103 (rueda 126, fiesta 130), lo que dice Token en el trapo 112 → 124, flecha y etiqueta de los minis 52/61 → 59/68; en `panel_vivo_peligros.js`, el enemigo apunta al pecho a 48 (antes 40) y el roce que asusta mide a 52. Probado (Playwright, 1280x720 con la fábrica y 390x844): hoja de poses sin cortes ni nada flotando, piernas y rodillas visibles al caminar y en el trapo, sin errores de página; costo igual (mediana 0,6 ms, p95 1,0-1,2 ms). Script `vivo_poses.py` en la carpeta de notas.
  - **PENDIENTE: kit de herramientas del mouse (pedido del usuario del 5-nov-2026: «agrégame un kit de herramientas para mi mouse para poder interactuar con los robots. Donde yo active una herramienta y al mover el mouse se mueva la herramienta que interactúe con los robots»).** Propuesta: barra en el HUD del edificio (`hudEdificio`/`boton`), una herramienta activa a la vez + «ninguna» (devuelve el arrastre y el zoom de la cámara y los clics de siempre: piezas del gabinete, buzón, letrero de otras sesiones), recordada en `localStorage`; la herramienta va pegada al puntero en coordenadas del mundo (`aMundo`) y todo entra a la simulación como colisión o fuerza, nunca como animación: **mano** (agarra un punto del muñeco —cabeza, mano o pie— y lo arrastra; al soltar lo lanza con la velocidad del mouse), **martillo de goma** (golpe graduado por la velocidad del mouse: `Trapo.golpe`/`lanzaRd`), **soplador** (empuje continuo hacia donde apunta), **bola de demolición** (cuerpo con resorte al mouse que choca con robots y muebles), **imán** (atrae a los cercanos), **pegatina enemiga** (suelta un enemigo con `Peligros` donde se da clic) y una más. Los robots reaccionan con el equilibrio (`tambalea`, agarre, pasos) y por cercanía (se apartan si la herramienta se acerca rápido). Cursor según la herramienta; táctil con el dedo. Puntos de enganche: el cuerpo vivo y el trapo usan el mismo muñeco de 7 puntos (`Cap.vivo`, `nace`/`adopta`); un golpe o agarre a un robot sin escena tiene que abrir una (`Trapo.golpe`, `solo()` en `panel_vivo_ragdoll.js`). Probar con Playwright (el panel integrado oculto no anima) arrastrando el mouse, consola, 390x844; nota aquí y commit aparte.
  - **Para el video «cómo se creó el motor Euphoria» (Edsonxn):** commits `c99deb7` (muebles, trampillas, primer equilibrio) y el de esta nota (equilibrio por controladores, golpes graduados, reacción por cercanía). Problemas resueltos: (a) el primer equilibrio usaba senos para bracear y pasos de duración fija → se rehízo con capture point y metas; (b) con el capture point, un empujón normal lo daba por caído al instante (2 de 10 se salvaban) → se cae solo si el peso queda más lejos de lo que alcanza un paso y tras 0,25 s (4 de 7); (c) los muñecos que nacían junto a un mueble salían disparados → se ignora lo que ya tocaban al nacer hasta que se separan; (d) la trampilla no tiene fondo y los brazos apuntaban «al suelo» a 1000 px → `sueloEn` usa un suelo cercano para reflejos y sombra; (e) al caer de piso, el techo del piso de abajo lo rebotaba → 1,6 s sin techo sobre el hueco; (f) quedarse tendido encima de un tubo → el tubo cuenta como soporte, se levanta encima y se baja de un brinco; (g) el hueco negro de la losa tapaba demasiado → solo la losa (12 px). Mejores tomas: `Trapo.euforia()` con «🏢 Toda la fábrica» (equilibrio al caminar y roces), `Peligros.prueba("enemigo")` (golpe de pegatina, graduado), `Peligros.prueba("trampa")` desde planta baja (cae al sótano: «¡CLANG!» en el tubo), `Peligros.prueba("mueble")`, `Trapo.prueba("choque")`; grabar con `Taller.ponDir(false);Taller.Cam.sigue=true` (scripts de Playwright en la nota de la sesión).
- **Actividades siempre que esté libre (30-oct, el usuario: «nunca se esté quieto mucho tiempo»):** basta con que el principal no tenga acción real (`principalAlDia`): no exige ayudante. En 3-4 s va al Descanso (`LIBRE_MS` + `quieto` de 1-2 s) y rota 27 actividades cada 10-12 s sin repetir hasta agotar la bolsa (`ACTIVIDADES`, `sigueActividad`): tortita, café, tele, amigos, planta, pescar, tejer, yoga, guitarra, patineta, burbujas, malabares, barrer, aceitarse, antena, gato, papalote, castillo, ping-pong, bailar, hamaca, pesas, picnic, ajedrez, selfie, dormir (corta, 5-6 s) y preguntar (con pelea; como mucho una vez por minuto y solo con un mini activo en escena). Con un proceso corriendo, cada 45 s va 6 s a su pose real. Cada una es una pose en `POSES` con su sonido del mismo nombre en `R`, que suena solo al empezar, bajo y corto (`Son.actividad`), con la casilla de Sonido. El letrero dice lo real: la espera del mini o del proceso, «Al día» si la sesión no escribe y no hay nadie, nunca un «Esperando…» de algo que no existe. Solo se queda dormido de seguido con la sesión terminada hace más de 20 min (`TERMINADA_S`), sin ayudantes ni procesos. El trabajo real del principal corta la actividad en ese cuadro, y un ayudante que termina corta para entregar. Lo que no escribió el usuario (encargo de la sesión que la lanzó, mensaje de otra sesión, resumen tras compactar) es tipo `encargo`, no «Tú» (`_AJENOS`). Los amigos son juguetes de cuerda (`juguete()`), utilería, no minis. En lo angosto el robot se separa del borde (`xAct`), un velo aparta las estaciones y los minis dejan sitio (`finZona`).
- **Variantes de los minis (30-oct):** `VM` en `panel_vivo.html`, 4-5 por tipo: rotan cada 7-10 s y `a` dice con qué acciones reales encaja; si la acción cambia y ya no encaja, cambia enseguida. Investigador: libros, laptop, pergamino, corcho, telescopio. Explorador: linterna, brújula, mapa, prismáticos, pala. Obrero: martillo, soldar, sierra, llave, ladrillos. Inspector: lupa, tabla, regla, sello, escáner. Rodador: rueda, bici, cinta, manivela. Cantor: micro, partitura, filtro, diapasón. Pintor: lienzo, rodillo, paleta, aerosol. Cargador: carro, hombro, banda, apilar. Probar una: `m.fija=Taller.VM[tipo][i]`.
- **La PC por piezas (30-oct):** franja de gabinete abierto arriba del lienzo (`PCH`, `gabinete()`; `K` y `sue` se miden en lo que queda debajo), con `/api/v2/sistema` cada 3 s (`pedirPC`, nunca con la pestaña oculta; una muestra con `edad` ≥ 20 s no cuenta, y sin datos 15 s todo sale apagado). CPU con ventilador y un LED por núcleo, GPU con ventiladores, temperatura y barritas de VRAM, RAM como líquido, C: y E: con plato y anillo de ocupación, y Red con paquetes (100 % de ánimo = 12,5 MB/s, referencia fija porque la API no da el enlace). **Discos (30-oct, el usuario):** el número es el espacio ocupado, pero ánimo, calor y luz salen de su lectura y escritura (`io_discos`: `tasas_discos` en `agente_vivo.py`, tiempo ocupado de `IOCTL_DISK_PERFORMANCE`, porque aquí `psutil` da `read_time` en segundos enteros; unidad → PhysicalDrive con `IOCTL_VOLUME_GET_VOLUME_DISK_EXTENTS`, y si no hay certeza la unidad sale apagada con su número). Lleno solo engorda: 18 % más ancho al 100 %. Escala igual en todas, interpolada (`animo`): 0-20 dormida, 20-60 contenta, 60-85 sudor, 85-95 roja con vapor y temblor, 95-100 alarma con ojos en espiral, humo y llamas. Tocar una pieza da su detalle; abajo sigue la gracia del robot. Con una pieza ≥ 95 % el principal va con abanico o extintor cada 2 min como actividad más (`urge`).
- **Torre, la PC hecha personaje (30-oct):** torre con patas, cara en la pantalla, cable de cola y ventiladores que giran con el uso. Vive en una columna a la derecha del taller (`AN()`, ancho > 900 px) o en un carril abajo (`TH`, en lo angosto). `tarea_pc` (`agente_vivo.py`) clasifica en el servidor el trabajo de mayor CPU o GPU en `tarea` {tipo, nombre, video, cpu, gpu}: `_NO_TAREA` deja fuera panel y vigilancia, y por debajo de `TAREA_MIN_CPU` (2,5 %) no es tarea. `/api/v2/sistema` ya no da `cmd` y `rol` pasa por `tapar()` (`proceso_publico`). 35 animaciones en `TAREAS`, rotan cada 9-12 s: render (amasar, carretilla, yunque, horno), revisar (contraluz, comparar, lupa), voz (partitura, gárgaras, espejo), mezcla (consola, espagueti, perillas), transcribir (máquina, dictado, tira), descargas (pesca nube, cinta, cesta), ia (pesas, carrera, cerebro), subida (empaqueta, estiba, cohete), comprimir (uvas, exprimir, prensa), libre (café, salvapantallas, siesta, estira) y genérica (manivela, engranes, palanca). Lo desconocido es `generica`. Cambiar de oficio exige dos muestras iguales; intensidad, sudor y ánimo siguen el uso real; su letrero dice «nombre · CPU n %». Si trabaja y el principal está libre, cada 50 s va a mirarla, echarle porras o aire. Probar: `Taller.datosPC({...muestra,tarea})`, `Taller.torre.fija`.
- **Reacciones (30-oct):** teatro disparado por datos reales (`datosPC`, `RX`, `lanzaRx`); el letrero dice solo la cifra, las reacciones no crean minis y el principal entra solo si está libre. Mínimo 45 s por tipo y 5 min si la causa sigue igual. Disparadores: `susto` GPU/CPU ≥ 95; `calor` GPU sube ≥ 8 °C en 30 s (la API no da temperatura de CPU); `ram` ≥ 90; `disco` C: ≥ 90; `apagon` comando del principal con error en vivo; `red` menos de 0,01 MB/s durante 60 s (dice «Sin tráfico», la API no distingue caída); `rendfin` la etapa deja `video`/`final`; `normal` CPU, GPU o RAM ≥ 85 vuelve a < 60. Sin minis las hace el principal solo; si tampoco está libre, se descartan a los 20 s. Probar: `Taller.datosPC(muestra)`, `Taller.limpiaRx()`.
- **Texto limpio (30-oct):** `sin_markdown()` quita enlaces `[texto](#local_…)`, `**`, `*`, backticks, vallas y títulos de lo que dice el agente, los cierres, los extractos de página y los mensajes. El letrero y la etiqueta de los minis guardan `margen()` (22 px o 1,2 % del ancho): la captura del usuario perdía 17 px por lado a 1920 y la página no tiene desborde.

### El mundo del taller (`nucleo/panel_vivo_extras.js`, 30-oct-2026)

Las 12 ideas que eligió el usuario, en un módulo aparte: entran por `Taller.Cap` (capas `fondo`, `medio`, `encima`; `atras`, `cuerpo`, `cabeza` del robot; `clic`) y `/v2/vivo/extras.js`. Editarlo no exige reiniciar el panel. Datos en `/api/v2/vivo/mundo?video=&canal=` (`agente_vivo.mundo`, solo archivos locales, caché de 30 s) y en `/api/v2/agente` (`contexto`, `pregunta`). Probar: `Extras.prueba("bug"|"jefe"|"relevo"|"usuario"|"pregunta"|"carta"|"loteria"|"logro"|"estreno"|"resumen"|"lluvia"|"tormenta"|"canal:<alias>")`, `?canal=<alias>`, `?fiesta=muertos|navidad`, `?dorado=1`.

- **Taller por canal (`TEMAS`):** paleta, pared y lo que lleva el robot, para los 13 canales; LogIA y Cronopapel añaden filtro CSS al lienzo. Un tema nuevo es una fila.
- **Fiestas:** Día de Muertos del 28-oct al 3-nov (papel picado, cempasúchil, catrina y ofrenda con los `retirados` reales de todos los canales) y Navidad del 12-dic al 6-ene.
- **Ventana:** hora real; las nubes y la lluvia salen de los fallos en las últimas 15 acciones del principal (5 o más: relámpago).
- **Bugs y Jefe Render:** un fallo en vivo suelta un bicho que crece si se repite y muere con el siguiente comando bueno. El jefe sale en las etapas `video` y `final`; su vida es el progreso real de la etapa.
- **Relevo:** batería con los tokens de trabajo contra el corte (el mismo cálculo de `hook_contexto.py`; base de 100 mil si la sesión pesa más que `COLA_BYTES`). La escena sale con `start_session` que dice «continúa», con `hand_off_to_session` o cuando la página salta a otra sesión.
- **El Jefe y «Te espero»:** cada mensaje del usuario baja en una pantalla. «Te espero» sale con `wrap_up` con `ask`, `AskUserQuestion` o `ExitPlanMode`, y pone 🔔 en la pestaña. Los permisos pendientes no quedan en el transcrito: no se detectan.
- **Estreno:** MASTER de hace menos de 30 min y aún no visto (solo pantalla ≥ 900 px) o botón 🎬: telón y sus primeros 15 s. Con sonido si la casilla está marcada.
- **Material real:** la banda lleva imágenes de `medios`, `pegatinas` y `miniatura_flow`. La radio pone un trozo de `voz/final` al terminar un comando de voz (con la casilla de Sonido) o al tocarla.
- **Pared:** trofeos con miniatura local y vistas de las últimas métricas, noticiero con estrenos y cifras, buzón con `canales/comentarios/<alias>.json` (cada 75-105 s si está libre, o al tocarlo). Solo hay comentarios en los cuatro canales de videojuegos.
- **Lotería:** 9 de 18 cartas, fijas por sesión y marcadas con eventos reales.
- **Experiencia:** `nucleo/datos/uso_panel/vivo_progreso.json`, por sesión y con `max`. No es retroactiva: cuenta las sesiones que el panel lee desde el 30-oct. Trajes: bufanda Nv. 3, capa 6, corona 10, aura 15; robot dorado en 1 de cada 64 sesiones.
- **Resumen:** botón 🎞, ~1 min de momentos de la sesión en un lienzo propio, exportable a `.webm` sin audio. No usa capturas del navegador, porque pueden enseñar Studio o el correo.

**Edificio (31-oct-2026; pedido del usuario: «no se ve todo amontonado»):** el taller es un edificio de 6 pisos (`PISOS`/`LUGAR` en `panel_vivo.html`): sótano con gabinete y Torre, planta baja de descanso, Guion y voz, Arte, Montaje y azotea con Subida. Cada piso es la franja de antes apilada: las x llevan el piso (`piso*10 + fracción`; `pisoDe`, `fr`, `enP`), `avanza()` lleva a robots y minis por escalera (un piso) o elevador (dos o más, si está libre). Cámara con rueda, arrastre, doble clic y dos dedos; botones de piso, 🎯 seguir y 🏢 todo, dibujados en el lienzo. `Cap.encima` se dibuja sobre el vidrio (`dim()` fuera de un piso da medidas de pantalla). Con `EN_VIDEO` (robotaller.py, canal Edsonxn) o `?clasico` sigue la franja única. **Comprobado el 31-oct:** viajes con cambio de destino (el elevador se desvía), minis por la puerta, escenas entre pisos, cámara, clics, reacciones en la sala, 13 temas, 390x844, 360x640, 844x390, 1920x1080, `?clasico` y `robotaller.py prueba` (franja única). Trampas: `m.v` ya era la variante de animación de los minis, por eso el viaje se llama `via`; en una pestaña de fondo no corre `requestAnimationFrame` y `ahora` vale 0, así que nada que cuente tiempo puede arrancar con ese 0. Para probar con el panel oculto: `resize_window` y una captura lo despiertan. **Tres columnas (31-oct, pedido del usuario):** en escritorio (`body.edif`, más de 900 × 500 px) el lienzo va al centro con todo el alto, `#monitor` a la izquierda (`--izq`), `#lado` a la derecha (`--der`) con su propio scroll y la línea de tiempo abajo; `#cuerpo` usa `display:contents`, así el HTML y el teléfono no cambian. `#ses` ocupa una sola franja; `#etapas` y `#etaInfo` van sobre `#lado`. Un `ResizeObserver` vuelve a medir el lienzo, `zSigue` deja al menos 800 de ancho a la vista y un clic en la imagen del monitor la enseña grande (`#imgGrande`), porque la columna es angosta. Con 🏢 todo el edificio cabe entero a 1920x1080. **Modo director (31-oct, pedido del usuario: «como una película en tiempo real»):** botón 🎬 del lienzo; `Dir` en `panel_vivo.html`. `director()` vigila hechos reales cada cuadro y `hecho()` pide un plano con prioridad (9 error, 8 emergencia de la PC, 7 bicho y pelea, 6 entrega, Jefe, relevo y reacción normal, 5 elevador, subida y pregunta, 4 anuncio, 3 llegar a una estación); cada plano dura al menos 3,5 s salvo emergencias, con enfriamiento por tipo. Sin hechos, `recorrido()` alterna Token, minis, Torre y plano general. `camaraDir()` mueve con curva de entrada y salida, se abre en viajes largos e inclina o sacude en emergencias; `cinta()` pone barras, viñeta y rótulo. Tocar, arrastrar o usar la rueda lo aparta 12 s (`TREGUA`); 🎯 y 🏢 lo apagan. Se recuerda por visor en `localStorage` (`vivo_director`) y `prefers-reduced-motion` quita inclinación y sacudida. Los extras le pasan bichos, Jefe, relevo y anuncios por `Cap.drama`. Con `EN_VIDEO` y `?clasico` no corre. **Pantalla completa, TV y narrador (31-oct, pedido del usuario):** botón ⛶ del lienzo (`ponCine`): `body.cine` pone `#taller` fijo sobre todo y pide la Fullscreen API; sin ella (iPhone) se queda a toda la ventana con el CSS. Esc o ⛶ salen. Enciende el director y al salir deja el modo que había. **TV** en la azotea (`TV`, `tvGrande`, `tvPinta`), solo en pantalla completa: como el lienzo tapa la página sin ocultarla, `#mcuerpo` sigue maquetado y la TV lee de ahí título, imagen, líneas de código o texto, en un canvas aparte cada 450 ms; no pide nada nuevo al servidor ni abre nada en el túnel. El director corta a la TV con imágenes, mensajes del usuario y cierres. **Narrador** (casilla 🎙, apagada por defecto, `vivo_narrador`; también botón 🎙 en pantalla completa): `VOCES` son plantillas por tipo de plano, `narra()` lo llama `arranca()`, habla con `speechSynthesis` y prefiere voz es-MX, es-419 o es-US; cero tokens y cero créditos. Una frase a la vez, lo urgente (prioridad 7 o más) corta lo demás, 6 s de pausa, `Son.baja` baja los sonidos y `cinta()` dibuja la frase como subtítulo. Solo usa piso, estación, tipo de mini y cifras tipo «GPU al 99 %»: nunca rutas, títulos ni texto del monitor. Sin voz en español, lo dice el aviso de la casilla. **Toda la fábrica (31-oct, pedido del usuario):** pestaña 🏢 al inicio de `#ses` (`Flo`, `vivo_fabrica`). Todas las sesiones, también la elegida, son robots con estado propio y la elegida solo es el foco (`Flo.foco`): cambiar de sesión mueve la cámara y cambia TV, monitor, Plan e Historial, sin tocar a ningún robot (usuario, 31-oct: «el edificio debe continuar igual»). Token no se dibuja y copia al robot enfocado, así cámara, director y HUD lo siguen sin más código; no recibe minis ni escenas, y mientras dura el modo no cambian el tema de canal, trofeos ni buzón, y no hay relevo, Jefe, bichos ni lotería. Quien estuvo en foco se queda 20 min. Cada sesión de los últimos 20 min es un robot con estado propio (`fabrica()`, `pasaFlota()`, `dibujaFlota()`), con color y letrero, hasta 12 y el resto como «+N». Cada robot lee solo su fila de `/api/v2/agente/sesiones` (`accion` y `minis`, de `_resumen()` en `agente_vivo.py`: lo que ya está en memoria, cacheado 4 s y solo tipo de acción, sin texto), así no se mezclan eventos. Sin escribir 150 s va al descanso, a los 20 min sale por la puerta; una sesión nueva entra por la calle. Varios en una estación se acomodan al lado; si el elevador está ocupado, usan la escalera. Un toque enseña qué hace y otro lo enfoca. **Uniformes (31-oct, pedido del usuario):** `UNI` en `panel_vivo_extras.js`, uno por canal más `fabrica` para sesiones sin canal: `c` color del cuerpo, `t` torso, `k` cabeza y, opcionales, `manga`, `mano`, `pierna` y `zapato`, todo dibujado por código. Cada robot lleva su clave en `P.uni` y `figura()` no depende del canal global; el canal de cada sesión lo añade `panel_v2.py` a `/api/v2/agente/sesiones` y sale de `canal_de` en `panel.py` (panel.json > canal publicado > línea `- canal:` del `ESTADO.md` > docstring del guion). `n64_secretos` salía como Warcraft, con casco de cuernos, porque heredó ese docstring de `_plantilla_yt`; por eso la plantilla ya no nombra canal. Los minis conservan su gorro de oficio y visten el torso. Gaming es un fontanero retro (31-oct, pedido del usuario): gorra roja con «G», bigote, camisa roja, overol azul con botones amarillos, guantes blancos y zapatos cafés, sin logos ni arte de terceros. Ligoleyen (31-oct, pedido del usuario) lleva saco azul marino, camisa blanca, corbata dorada y zapatos negros, sin sombrero, como comentarista de deportes; Edsonxn es el del traje negro, corbata roja y sombrero. Crónicas de ligoleyen no tiene `canales/<alias>.json`, así que en el panel sus videos siguen como «experimento»: solo En vivo la reconoce, en `_canal_vivo` de `panel_v2.py`, por la línea `- canal:` del `ESTADO.md`. Sirve en el modo de una sesión (`Cap.uniSesion`) y en la fábrica, con leyenda abajo y el nombre del canal al tocar al robot. La corona de la fiesta va encima y los trajes de nivel siguen siendo de Token. Con `EN_VIDEO` y `?clasico` no se usa, y ahí siguen los trajes de `TEMAS`. El director salta a errores, cierres y llegadas de cualquier robot, y su recorrido los alterna con Token. Sondeo cada 3 s, por el túnel cada 15 s, nada con la pestaña oculta. `Yo` indica quién hace la pose, para que lo que suelta no salga de Token.

**Cambiar de sesión (31-oct-2026; pedido del usuario):** elegir una sesión, nueva o ya vista, en cualquiera de los dos modos, salta de golpe a la antepenúltima acción (`irTramo()`, `TRAMO=3`) y reproduce solo las últimas hasta quedar al día, sin recorrer la historia; el monitor conserva lo anterior hasta que llegan los datos y `S.gen` descarta las respuestas pedidas antes del cambio. La línea de tiempo sigue yendo atrás a mano y «Repetir» actúa igual que antes.

**De quién es cada video (31-oct-2026):** una pestaña de video enseña solo la sesión que lo produce (`Sesion.video` en `nucleo/agente_vivo.py`): cuentan los `fab.py <v> <etapa>` y las ediciones en `videos/<v>/`, pero no `panel.json` ni `ESTADO.md` (`_PAPELEO`), y una sesión que toca más el panel que el video (`_SISTEMA`) sale con su propio nombre. Los kits de `nucleo/` (`mg_*`, `peg_estilos`) no cuentan como sistema: se editan produciendo. `agente_vivo.py` se recarga solo al cambiar.

**Quién está en «Toda la fábrica» (31-oct-2026; pedido del usuario):** solo entran la sesión elegida, las que tuvieron actividad hace menos de 5 min (`GRACIA_S`), las `ocupada` (piensa, espera un comando, comando de fondo o ayudante activo; cada aviso caduca a los 15 min, `ESPERA_S`) y las que tienen un proceso de su video en la PC; a los 150 s sin actividad van al café y a los 5 min salen a la calle. Cada robot conserva su sitio y los letreros se escalonan. Las pestañas de `#ses` siguen mostrando las sesiones recientes.

**En el teléfono (30-oct-2026):** dirección fija **`clicknbusiness.com.mx/vivo/`** (carpeta de `DOMINIO_EXTRAS`, mismo reenvío al túnel que `/panel/`), botón 🤖 en la cabecera del panel móvil y otro en la ficha de cada video.
`nucleo/panel_vivo_movil.js` (+ el CSS `max-width:900px, max-height:500px` de `panel_vivo.html`): una sola pantalla sin desplazar: taller arriba y pestañas Ahora / Historial / Plan; pausa y línea de tiempo al pie, Sonido, Repetir y velocidad en «⋯»; acostado, taller a la izquierda.
Por el túnel (`REMOTO`) pregunta cada 5/8/30 s en vez de 2,2/3/8: unas 1 300 peticiones por hora abierta, ~1 KB cada una sin novedades, y nada con la pestaña oculta. La vuelta `←` lleva a `/v2/movil`.

## Vista «La obra» (`/v2/obra`, 19-nov-2026, pedido del usuario)
Escena tipo estrategia en tiempo real (vista 3/4, bosque, arte ORIGINAL de Flow estilo RTS medieval de fines de los 90, nada
copiado de ningún juego) con lo que se está produciendo: cada video en obra es un edificio que crece por etapas
(cimientos < 30 % · armazón < 70 % · taller), con vistazos de sus `previews/` en la pantalla del techo; aldeanos con la
túnica del color del canal acarrean madera, silicio, componentes y película, y otros martillan. Huecos «por llenar» =
terreno con estacas y el logo del canal. Plan y detalle: `nucleo/obra/LEEME.md`.
- **Dónde:** clic en una obra de la ruleta «En producción» (pestaña «Canales», `estadisticas.html` → `abrirObra(v)`,
  pop-up con iframe; ✕, Esc o clic fuera cierran) y vista 1 de la tele (`?tele=1`). Rutas en `panel_v2.py`
  (`_obra_get`, `obra_datos` con caché de 20 s): `/v2/obra[?video=X|?tele=1]`, `/api/v2/obra`, `/v2/obra/img/<n>`,
  `/v2/obra/sonido/<n>` (lista blanca `[a-z_0-9]`).
- **Motor:** `nucleo/panel_obra.html` (canvas 2D, mundo 3200x1800, suelo horneado, cámara RTS con recorrido automático y
  mano en el pop-up, HUD, minimapa, sonido WebAudio de ElevenLabs en `nucleo/obra/sonido/`, fuera de git).
- **Arte:** `python nucleo/obra/preparar_arte.py` recorta `nucleo/obra/flow/*.jpg` (fondo magenta, fuera de git) en
  `nucleo/obra/img/*.png`. **Aldeanos = hojas de animación de Flow** (19-nov, el usuario: «secuencia de imágenes… en 1
  imagen una hoja de varias imágenes»): `preparar_arte.py aldeanos` segmenta `flow/ald_<anim>.jpg` por la túnica azul
  (#1f4fff; cada pedazo suelto —hacha, caja, costal— va con su túnica), escala por la túnica (de pie = 80 px en el archivo,
  40 en pantalla), ancla = centro de la túnica y piso mediano de las botas por fila, y saca tiras de cuadros iguales
  `img/ald_<anim>.png` + 8 tintas `img/ald_<anim>_<0-7>.png` (túnica teñida en HSV con los `COL` del motor),
  `img/aldeanos.json`, `img/hoja_aldeanos.jpg` (revisión) y reescribe la línea `ALD_META` de `panel_obra.html`.
  Animaciones: caminar 12, cargar 8 (costal al hombro, al volver), hacha 6, martillo 6 (también la sierra), recoger 6
  (componentes/película y al descargar, al revés). `pico` aún no tiene hoja (Flow marcó actividad inusual): el minero usa
  `hacha` hasta que exista `flow/ald_pico.jpg` (se toma sola al correr `aldeanos`). En el motor: `aldPose(a)` elige
  animación y cuadro (caminar por distancia, `ALD_PASO` = 46 px por ciclo; herramienta por `a.fase`, el golpe con sonido
  en `.82` = cuadro 4), `dibAld` = una `drawImage` espejada a la izquierda; la tinta se pide al primer uso y mientras
  llega va la túnica azul de base; en la tele cada tira se reduce una vez a canvas, cuadro por cuadro. Costo medido en la
  PC (`?tele=1`, 10 aldeanos): 0,17 ms por cuadro para todos los aldeanos, 1 ms el cuadro completo.
- **Materiales reales del video (19-nov, el usuario: «los recursos como los segmentos de voz, clips, efectos… con su
  contador»):** `obra_materiales(p)` en `panel_v2.py` saca de las etapas de `/api/v2/estado` cada material con
  `{id, nombre, unidad, hecho, total, progreso, sitio}` (`OBRA_MATERIALES`): Guion (frases) y Música (8 pistas fijas) →
  bosque; Voz (tomas, «a/b tomas» o la cifra de «listo») → mina de silicio; Clips (`flow`, total = «N beats») → carreta
  de película; Efectos (`sfx`, 24 fijos; fuera si está omitido) → taller de piezas. Sin cifra en `detalle`: progreso ×
  total. En el motor: la barra de arriba y el panel de la obra muestran los materiales de la obra enfocada con su cuenta y
  barrita; letrero en cada sitio («Mina · Voz» + «Voz: 40/116»); pila de cada material frente al edificio (`DEPM`,
  `dibPila`) que crece con lo entregado. Los recolectores solo van por lo que falta (`faltan`, `asignar`); con todo
  completo se vuelven constructores. Al refrescar (cada 20 s = caché de `obra_datos`), si una cuenta sube, `llegaReal`
  manda hasta 3 aldeanos de vuelta con esa cantidad (`a.trae`): al descargar sube la pila, sale «+N Voz» y suena la
  descarga más fuerte. Si una cuenta baja (se rehízo), la pila baja sola.
- **Al ritmo de lo real (19-nov, el usuario: «hasta que de verdad se genere o descargue es cuando sacan el recurso…
  mientras no haya recursos… no se mueven»):** no hay viajes de mentira. El recolector llega a su sitio y pica, tala o
  recoge SIN PARAR (`trab` sin plazo) hasta que `llegaReal` le pone `a.trae`; entonces termina el golpe y vuelve cargado.
  Si va de ida, llega, da unos golpes y vuelve con él. Si su material se completa, vuelve vacío y `asignar` lo reasigna
  (o lo vuelve constructor). Los constructores solo trabajan con `o.trabajo > 0`: segundos de trabajo que da cada
  entrega real (`darTrabajo`, 6 + 1,5 por unidad, máx. 30) y cada avance real del `progreso` de la obra (400 s por
  unidad de progreso, entre 10 y 40); se gastan mientras martillan (tope 90). Sin trabajo: estado `quieto`, de pie en su
  lugar. Al abrir, 70 % de los recolectores ya trabajando en su sitio y los constructores quietos. El panel de la obra
  dice «🔨 construyendo» o «esperando material».
- **Solo lo que avanza + ocio vivo (19-nov, el usuario: «si no se están descargando clips esos aldeanos no deberían de
  trabajar en eso» · «parece una animación en bucle»):** la API no dice qué corre; la página lo deduce de las subidas
  reales de `m.hecho` (`marcaAvance` en `llegaReal`). Material activo (`activo`) = falta y subió hace menos de 3 veces su
  intervalo entre subidas (90 s a 10 min; reloj `RELOJ`). Al abrir nada está activo: recolectores en el campamento
  frente a las pilas (`campo`, y = o.y+135…185) y constructores en su lugar, en ocio al azar (`nuevoOcio`/`actOcio`:
  parado girando, sentado comiendo pan (hoja `sentado`, 0→5→0 y pausa), charla con el ocioso más cercano (hoja `platicar` y burbuja «…»), dormir (hoja `dormir` y «z» que sube), estirarse (hoja `estirarse`, una vez),
  mira la obra, paseo corto en el campamento). Al subir algo real: hasta 3 salen por él (`salir`: estado `arranca`,
  pasando entre las pilas por `HUECOS`), los demás ociosos van a trabajar lo que avanza (`repartir`), el recorrido
  automático sigue al que carga (`seguirCarga`), y la cifra de la barra brilla al subir (clase `sube`). Si deja de
  avanzar, vuelven vacíos al campamento (`alCampo`). El letrero de cada sitio dice «en marcha» o «parado». Probado en
  el navegador con datos simulados: 0 golpes y 0 cargas sin avance real.
- **Capas (19-nov):** cimientos = capa de suelo y su letrero aparte; las rutas (`ruta`) rodean cualquier edificio (la
  propia obra por un costado, las ajenas por delante o por detrás), los constructores se mueven por el frente (`PERIM`),
  y lo horneado junto a una ruta (`PASO`, `pisado`, `tapado`) se ordena por y o se quita.
