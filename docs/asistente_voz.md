# El Profeta: asistente de voz en tiempo real en la tele (1-dic-2026)

> **APAGADO PARA SIEMPRE (Edson, 28-dic-2026: «apagalo para siempre ya ni lo uso»).** Ya no arranca con Windows: `Profeta_inicio.vbs` salió de la carpeta Inicio y quedó guardado en `nucleo/asistente/`. No prenderlo por cuenta propia; solo si él lo pide (`fab.py asistente`). Apartaba ~3,4 GB de memoria. La VOZ del Profeta (carrusel, videos) no depende de este servicio y sigue igual.

Pedido del usuario (1-dic-2026): platicar con Claude **por voz, de forma natural, viéndolo en la tele**, con información de
la Fábrica y de CNB y **gráficas o animaciones 2D en pantalla**. Que conteste al instante («la parte prefrontal») y que lo
pesado se piense por detrás. Él eligió: micrófono = **WO Mic** con el celular en la mano, voz = **el Profeta**, y el camino
**híbrido barato** (no ElevenLabs Agents) después de comparar costos.

```
python fab.py asistente                 # lo abre en la tele (Puente TV); si no está, en la PC
python fab.py asistente --sin-tele      # solo en la PC
python fab.py asistente --mic WEBCAM    # otro micrófono (por defecto «CABLE Output» = app Mic WiFi del celular; WO Mic, WEBCAM, Astro…)
python fab.py asistente --sin-mic       # solo escrito, desde /control
python fab.py asistente --prueba        # sin claude: repite lo que oye y enseña una gráfica (probar oído, voz, tele)
python fab.py asistente --callado       # arranca dormido, sin tele ni saludo (así arranca con Windows desde el 2-dic)
```
- Pantalla: `http://<ip-pc>:8796/` (la abre la tele sola). **Control** (celular o PC): `http://<ip-pc>:8796/control`
  → escribir en vez de hablar, **✋ Cállate**, despertar/dormir, silenciar el micrófono, quitar la gráfica, gasto.
- Despierta al decir **«Profeta»**; sigue escuchando 150 s después de la última plática; «descansa» lo duerme.

## Cómo funciona (dos cerebros)
| Pieza | Qué es | Latencia medida (1-dic) | Costo |
|---|---|---|---|
| Oído | WO Mic → cortes por voz (webrtcvad, 0,75 s de silencio cierran la frase) → faster-whisper **large-v3-turbo en la GPU** (1,6 GB) | 0,3-0,5 s por frase | 0 |
| Corteza | **un** `claude -p` con **haiku** que se queda abierto (`--input-format stream-json`): contesta en streaming con el «resumen vivo» | pendiente de medir (falta la sesión de Claude) | plan MAX |
| Relleno | si la corteza tarda > 1,5 s, el Profeta dice «Veamos.» / «A ver.» (en caché, ya no se cobra) | instantáneo | 0 |
| Investigador | `claude -p` con **sonnet** por encargo, SOLO LECTURA en `C:\FabricaAnimaciones` + `C:\CNB`; devuelve qué decir + una pizarra | 20 s - 3 min | plan MAX |
| Voz | el Profeta (`HNSF1CTQmub252yhXROX`, `eleven_v4_turbo`, estabilidad 0,5, plano como en Runa), una frase por llamada | 0,65 s (30 car.) · 1,7 s (120 car.) | 0,04 US$ / 1 000 car. |
| Tele | página 1920×1080 en Puente TV (`tele.web`): el Profeta animado (ojos y boca de luz con el audio, runas al pensar, ondas al escuchar) + **pizarra** | — | 0 |

- **Por turnos:** el oído se apaga mientras el Profeta habla y 0,45 s después (si no, se oye a sí mismo por las bocinas de
  la tele). Para cortarlo a media frase: ✋ en `/control`.
- **Corte por voz (2-dic, decisión de Edson):** mientras habla, el oído queda de GUARDIA (`oido.py`): solo pasan frases
  cortas (≤ 3 s, cierre a 0,35 s) que suenen ≥ 2,5× el eco medido de la tele, y whisper las oye sin el VOCAB. Si dicen
  «Profeta» (o, solas, «basta», «alto», «cállate») → `servidor.py:guardia()` lo calla, queda escuchando y a la corteza le
  cuenta en qué iba. «Profeta, mejor dime X» = callar + X como pregunta. Si la frase se parece a lo que él mismo dice, es
  eco y se ignora. `--sin-corte` vuelve al sordo total. Si corta solo o no te oye: ajustar `GUARDIA_ECO`/`GUARDIA_MIN`.
- **Resumen vivo** (`nucleo/asistente/datos.py resumen`, 0,7 s, cada 5 min): canales con suscriptores/vistas/retención de
  la última medición, próximas publicaciones, lo publicado en 7 días y los videos con movimiento en 4 días.
- **Pizarras listas** (se muestran al instante con `<<MOSTRAR: id>>`): `canales_suscriptores`, `canales_vistas_90d`,
  `canales_numeros`, `proximas`, `recientes`, `en_curso`. Tipos de pizarra: barras, lineas, dona, numeros, lista, tabla.
- **Por voz solo lee.** Subir, publicar, programar o borrar → se le pide a Claude Code. El investigador solo tiene Read,
  Glob, Grep y unos pocos comandos de lectura (`datos.py`, `fab.py estado`, `cnb.py shortlist|gasto`, `git log`, `ls`).
- **Firewall:** la primera vez pide permiso de administrador para la regla «Profeta asistente 8796» (TCP, solo red local),
  como las de 8741 (tablero) y 8790 (EN VIVO). Si no se da, usa el 8790 si está libre.

## Hilos: el Profeta como orquestador de Claude Code (2-dic-2026)
Pedido del usuario: que el Profeta sea un puente — Edson le pide trabajo por voz, el Profeta abre un **hilo** (una sesión
de Claude Code) por tarea y le va contando cómo va. `nucleo/asistente/hilos.py`.
- Cada hilo es una **sesión en segundo plano** (`claude --bg -n "Profeta N · título"`) en `C:\FabricaAnimaciones`, en
  modo automático (el clasificador aprueba lo seguro), con CLAUDE.md y la memoria como cualquier sesión. Edson la ve con
  `claude agents` y la abre con `claude attach <id>` (el id sale en la tele y en `/control`).
- **Nada arranca sin el «sí» de Edson:** la corteza propone (`<<HILO: título | instrucción>>`, `<<HILO_MENSAJE: n | texto>>`,
  `<<HILO_DETENER: n>>`), la tele enseña la tarjeta «¿Abro este hilo?» y el SERVIDOR (no la corteza) espera un «sí» corto
  (≤ 8 palabras, sin «pero»; 150 s) o los botones Sí/No de `/control`.
- **Lo irreversible no va por voz:** cada hilo trae reglas (no subir, publicar, programar ni borrar; no `avisar`/`tele`,
  porque la tele la usa el Profeta; un render a la vez) y permisos denegados (`yt subir/publicar/aplicar/monetizado`,
  `git push`, `rm -rf`…).
- **Seguimiento:** cada 4 s lee `claude agents --json` (0,4 s) y la conversación del hilo
  (`~/.claude/projects/C--FabricaAnimaciones/<sesión>.jsonl`): pasos, en qué anda y su último mensaje. Al terminar el turno,
  el Profeta lo cuenta; si el hilo preguntó algo, se lo pregunta a Edson y manda la respuesta (`claude stop` +
  `claude --bg --resume <sesión> "<mensaje>"`, misma sesión). También informa qué OTRAS sesiones de Claude Code trabajan.
- Máximo 2 hilos trabajando a la vez (`--hilos N`): cada uno gasta cupo del plan MAX como una sesión normal.
- Registro: `nucleo/datos/asistente/hilos/registro.json`.

## Tabla de costos (por minuto de plática)
Supuestos: el Profeta habla ~900 caracteres por minuto de voz y, en una plática, habla más o menos la mitad del tiempo
(≈ 450 caracteres por minuto de plática). Pesos a 18 MXN por dólar (referencia; ajústalo al del día).

| Opción | US$ / min | US$ / hora | MXN / hora | Créditos ElevenLabs / hora | Primera respuesta | Voz del Profeta |
|---|---|---|---|---|---|---|
| **Híbrido (lo construido)** | **≈ 0,018** | **≈ 1,10** | **≈ 20** | ≈ 5 400 | ~1,5-3 s (relleno al 1,5 s) | ✅ |
| ElevenLabs Agents (lo de Edda) | ≈ 0,091 (0,08 plataforma + 0,011 LLM, **medido** en 70,7 min) | ≈ 5,50 | ≈ 99 | ≈ 27 700 (461/min medidos) | ~1 s, con interrupción natural | ✅ |
| Chatterbox todo local | ≈ 0 (solo luz) | < 0,03 de luz (~250 W) | < 1 | 0 | 3-6 s por frase; choca con los renders | ❌ (otra voz) |

- En el híbrido **solo se cobra la voz**: el oído es local y los dos Claude entran en el plan MAX (gastan cupo del plan,
  no dinero). Los rellenos y frases repetidas salen de la caché (`nucleo/datos/asistente/cache_voz/`).
- Medido en las pruebas del 1-dic: 515 caracteres cobrados = 101 créditos (cuenta 3, 0,2 por carácter) = **0,02 US$**.
- Gasto real en vivo: esquina de la tele y `/control` («Voz hoy»), o `python nucleo/asistente/voz.py gasto`
  (lee `nucleo/datos/asistente/gasto.jsonl`).
- Para comparar: una plática de 20 min ≈ 0,36 US$ con el híbrido · 1,80 US$ con Agents · 0 con Chatterbox.

## Antes de la primera plática (pasos del usuario)
1. **Sesión de Claude en la terminal** (el 1-dic estaba vencida y sin token de renovación; también la usa el EN VIVO):
   abrir una terminal, correr `claude` y escribir `/login`. Sin esto la corteza dice «Mi mente está desconectada…».
2. **WO Mic:** abrir WO Mic en el celular (Wi-Fi → Iniciar) y conectar el *WO Mic Client* de la PC a esa IP. El
   asistente avisa «WO Mic está mudo» si no llega sonido.
3. `python fab.py asistente` → aceptar la ventanita de administrador la primera vez (firewall).

## Archivos
`nucleo/asistente/servidor.py` (orquesta; aiohttp en 0.0.0.0:8796) · `oido.py` · `cerebro.py` (Corteza + Investigador) ·
`voz.py` · `datos.py` · `pantalla.html` · `control.html`. Datos (fuera de git): `nucleo/datos/asistente/`
(`cache_voz/`, `gasto.jsonl`, `conversaciones/<fecha>.jsonl`, `_claude/`).

## Siguientes mejoras posibles
- Medir la latencia real de la corteza con haiku y, si pasa de ~2 s, bajar el prompt o probar `--effort low`.
- App propia en el celular (mantén para hablar + ✋ + texto de lo que entendió) en lugar de WO Mic.
- PENDIENTE (4-dic, Edson: «ahorita no»): el teléfono oyó audio de fondo (serie/juego) de 18:10 a 18:24 y cada frase lo
  mantuvo despierto; la corteza leyó «cuchilla» y repitió alertas de crisis 15 min (gasto de voz). Idea: por el teléfono
  atender solo con «Profeta» u orbe, sin ventana de 150 s; descartar frases sin sentido seguidas.
- Modo «premium» con ElevenLabs Agents para interrumpir a media frase con audífonos.
- Que el Profeta avise solo cuando termine un render o una subida (escuchar `fab.py avisar`).

## «Adiós Profeta» cierra su pantalla (2-dic-2026, pedido de Edson)
«Adiós / hasta luego / buenas noches (Profeta)» → se despide, se duerme y cierra su pantalla en la tele (`tele.cerrar_web`,
vuelves a lo que estabas viendo). El oído sigue de guardia: «Profeta» / «oye Profeta» la vuelve a abrir (`traer_pantalla`).
También cierra si la corteza manda `<<DORMIR>>`. Código: `servidor.py` → `ADIOS`, `cerrar_al_terminar`, `cerrar_pantalla()`.

## Tanda 1: puente a Claude Code con imágenes, videos y avisos (2-dic-2026, pedido de Edson)
Código: `nucleo/asistente/acciones.py` (mixin de `Asistente`) + `obras.py` (buscar video por nombre, avance, proyectos, YouTube).
- **«¿Cómo va el video X?»** → `<<AVANCE: X>>`: busca la carpeta por nombre o título (`obras.buscar`), pone una GALERÍA en la
  pizarra (miniatura, cuadro del MASTER, hojas de `previews/` más recientes) con opciones («ponlo», «continúalo»…) y la
  corteza cuenta el ESTADO. Las imágenes se sirven por `/m/<token>/<nombre>`: solo archivos que el Profeta eligió, dentro de
  un proyecto conocido y nunca nada que parezca secreto (`obras.permitido`).
- **«Ponlo»** → `<<VER: video>>`: MASTER (o avance) a pantalla completa en la pantalla del Profeta (`#cine`); «Profeta» lo pausa,
  `<<CERRAR_VIDEO>>` lo quita. Sin MASTER pero subido → YouTube.
- **YouTube** → `<<YOUTUBE: búsqueda o id>>`: yt-dlp resuelve la búsqueda en la PC; al terminar de hablar, Puente TV abre la
  app de YouTube (`POST /abrir {url}`) y el Profeta se duerme (el audio del video no lo despierta; «Profeta» sí).
- **Otros proyectos**: `obras.PROYECTOS` (CNB, Veoci, Escáner, Noticias de Juchipila, Puente TV, Rayo, bot de WhatsApp, WoW
  Forever Voces; CalendarioPareja fuera a propósito). El investigador los lee (`--add-dir`, sin `.env`/tokens/_api.json) y
  puede devolver una pizarra `galeria` con rutas absolutas. Hilos en otro proyecto: `<<HILO: título | instrucción | cnb>>`.
- **Avisos de cualquier sesión de Claude**: `fab.py avisar` → `tele.por_profeta()` → `POST /api/aviso`. Con su pantalla al
  frente lo dice el Profeta; si Edson está en otra app sale el **MINI PROFETA** en la esquina de la tele (Puente TV, estilo
  `profeta`: figura `res/drawable-nodpi/profeta_mini.png` con boca de luz al ritmo de su voz), pausando lo que ve.
- **«No quiero avisos en 2 horas»** → `<<NO_MOLESTAR: 120>>`: el Profeta guarda los avisos (salvo urgentes) y la tele pasa a
  «no molestar» con hora de fin (`POST /modo {modo: silencio, minutos}`). `<<NO_MOLESTAR: 0>>` lo quita.
- **Proactivo**: vigía de renders (cada 90 s, `videos/*/salida/*_MASTER.mp4` nuevo → aviso con un cuadro y «¿lo pongo?»);
  hilo que termina con Edson en otra app → mini Profeta con el resumen.

## «Profeta» lo calla AL VUELO + el Profeta se modifica a sí mismo (2-dic-2026, pedidos de Edson)
- **Corte al vuelo**: en guardia el oído transcribe lo que llevas dicho cada ~0,45 s (`PARCIAL_*` en `oido.py`); si ya
  dijiste «Profeta», se calla en ≈ 0,6 s (medido en la GPU con una frase de prueba) y escucha al instante. La MISMA frase
  sigue grabándose como frase normal: «Oye Profeta, ¿puedes…?» le llega entera, sin repetirla.
- **Modificarse a sí mismo**: «Profeta, agrégate X / arregla Y» → hilo con proyecto `profeta` (`obras.PROYECTOS["profeta"]`:
  nota con su código, no detenerse ni matar python, `py_compile` y doc). Al terminar pregunta si se reinicia;
  «reiníciate» → `<<REINICIARME>>`: compila todo `nucleo/asistente/*.py` (si algo está roto NO se reinicia y lo dice),
  sale con código 3 y `fab.py asistente` lo vuelve a levantar (≈ 6 s; vuelve diciendo que ya estrenó los cambios).

## Esconder partes de su pantalla y MIRAR la tele (2-dic-2026, pedido de Edson)
Pedido: «que el Profeta pueda, cuando yo se lo pida por voz, quitar elementos de la interfaz de la tele y esconderlos, y que
pueda ver la pantalla de la tele para saber de qué le hablo». Código: `nucleo/asistente/vista.py` (mixin `Vista` de
`Asistente`) + `pantalla.html` (clases `body.sin-<elemento>` e `inventario()`). Sin cambios en Puente TV.
- **«Quita el reloj», «esconde las tarjetas», «deja solo tu figura»** → `<<OCULTAR: reloj, encargos>>` (o `todo`).
  Elementos: `encargos` (tarjetas de hilos/investigaciones), `reloj` (reloj + gasto), `gasto`, `estado`, `nombre` (letrero),
  `subtitulos`, `oido` (lo que entendió), `polvo`, `profeta` (su figura); `todo` = todos menos su figura. `pizarra` y
  `video` se cierran al momento (no se recuerdan). **Nunca** se esconden la tarjeta «¿Lo arranco?» ni las alertas.
  Se recuerda aunque se reinicie (`nucleo/datos/asistente/interfaz.json`) y va en el `[CONTEXTO · TELE]`.
  «Vuelve a poner todo» → `<<REAPARECER: todo>>` (o los que diga). Un nombre que no conoce → pregunta cuál.
- **«¿Qué es eso?», «esa gráfica», «¿quién sale ahí?»** → `<<MIRAR_TELE: qué busca>>`: el servidor junta y le manda a la
  corteza `[LO QUE SE VE EN LA TELE]` con IMÁGENES (bloques image en el stream-json de haiku; probado el 2-dic: leyó
  título y barras de una pizarra):
  1. **Inventario** de su pantalla (WebSocket `inventario?` → `inventario`): pizarra con título, textos de la gráfica,
     números, renglones, filas, fotos y opciones; video a pantalla completa con su segundo; tarjetas; subtítulo; alertas;
     qué está escondido.
  2. **Imágenes**: captura REAL de la tele por ADB (`adb exec-out screencap`) **solo si la depuración ya está conectada**
     (no intenta `adb connect`: el puerto cambia); si no, las fotos de la galería que enseña y el cuadro del MASTER en el
     segundo en que va. JPG ≤ 1024 px.
  3. Si Edson está en **otra app**: qué apps tienen audio/video según `/estado` de Puente TV (`diag.sesiones`). Sin
     ADB no ve el contenido de esa app y se lo dice.
- Para que vea TODO lo de la tele (YouTube, Netflix…): conectar la depuración inalámbrica (`adb connect <ip>:<puerto>` con
  el puerto de `adb mdns services`); mientras siga conectada, cada `<<MIRAR_TELE>>` trae la captura real.

## Sin confirmaciones (2-dic-2026, pedido de Edson)
«Cuando le pido algo, que lo haga». Los hilos, los mensajes a hilos y detenerlos arrancan AL MOMENTO: `servidor.proponer`
llama `confirmar(True)` directo (ya no sale la tarjeta «¿Abro este hilo?» ni caduca nada a los 150 s). La corteza tiene
prohibido preguntar «¿lo arranco?» o pedir permiso para abrir/enseñar algo, y tras un hilo del proyecto «profeta» se
reinicia sola (`<<REINICIARME>>`) cuando él no está a media plática. Los hilos (`hilos.REGLAS`) hacen el encargo completo
sin preguntar; solo preguntan si es imposible seguir. Lo irreversible (subir, publicar, borrar) sigue fuera de la voz.

## Tarjetas minimizadas y adelantar/atrasar el video (2-dic-2026, pedido de Edson)
- **«Minimiza las tarjetas», «hazlas chiquitas», «que no tapen»** → `<<TARJETAS: chicas>>`: las tarjetas de hilos e
  investigaciones quedan como pastillas pequeñas (icono, número y título corto) abajo a la derecha, también bajo la
  pizarra (la grande ya no las borra). «Agrándalas» → `<<TARJETAS: grandes>>`. Se guarda en
  `nucleo/datos/asistente/interfaz.json` (`tarjetas_chicas`), así que sigue igual tras reiniciarse; el control (`/control`)
  tiene el botón «Tarjetas chicas ⇄ grandes». Código: `vista.etiqueta_vista`, `pantalla.html` (`body.tarjetas-chicas`, `CHICAS`).
- **«Adelanta 30 segundos», «regrésale un minuto», «ponlo en el minuto 2»** → `<<MOVER_VIDEO: +30>>`, `<<MOVER_VIDEO: -60>>`,
  `<<MOVER_VIDEO: a 120>>` (acepta `-1:00` y `a 2:30`). `acciones.mover_video` espera a que termine su «va» y manda
  `video_mover` a la pantalla; `moverCine` mueve el video, lo vuelve a poner a sonar (al llamarlo «Profeta» se había
  pausado) y enseña 2,5 s «⏩ +30 s · 2:15 / 9:40» arriba a la derecha. Solo para los videos que pone él con `<<VER>>`; en
  la app de YouTube todavía no (haría falta un `POST /media/mover` en Puente TV con `transportControls.seekTo`, y
  actualizar la APK cierra la pantalla del Profeta).

## Si se cae, se levanta solo (2-dic-2026)
A las 9:55 el proceso murió con `0xC0000005` (violación de acceso en `ntdll`, dentro de una librería nativa: whisper/CUDA o el
audio) y `fab.py` no lo relevantó porque solo reiniciaba con código 3. Ahora `fab.py asistente` lo vuelve a levantar ante
cualquier caída (rc negativo o ≥ 0xC0000000, salvo Ctrl-C), hasta 5 veces en 10 min. Tras una caída vuelve CALLADO y
escuchando (`PROFETA_CAIDA`), sin abrir la tele ni saludar: «Profeta» lo trae. `faulthandler` escribe la pila de todos los
hilos en `nucleo/datos/asistente/caidas.log` para encontrar la causa la próxima vez.

## Modo ESPERA: «ok» / «te espero» (2-dic-2026, pedido de Edson)
Frase corta de Edson que sea solo «ok» o «te espero» (con o sin «Profeta», «gracias», «esta bien»…; regex `ESPERA` en
`servidor.py`, ≤ 6 palabras) → `entrar_espera()`: dice «Te espero.» (frase en caché) si no estaba hablando ni pensando,
y queda en **espera** (punto morado, «En espera · di «Profeta»», ojos entornados). En espera `despierto()` es falso
aunque algo renueve `despierto_hasta`, así que NADA de la sala le llega a la corteza (en `/control` sale «(en espera)»);
solo una frase con «Profeta» lo saca (`salir_espera`), igual que el botón Despertar o escribirle en `/control`.
No corta ni tapa nada: lo que ya estaba diciendo o pensando termina; hilos, encargos y avisos se siguen diciendo, pero al
callar vuelve a la espera (no a «Te escucho»). El oído sigue transcribiendo para oír «Profeta» (no hay otra forma de oír la
palabra), pero descarta todo lo demás. Si hay algo propuesto esperando el «sí», un «ok» suelto sigue valiendo como sí;
«te espero» siempre es espera. Diferencia con dormido: dormido se despierta solo con los resultados de hilos/encargos;
la espera no.

## Arranque con Windows y skill `profeta-tv` (2-dic-2026)
Pedido suyo: «conviértelo en skill simple y que arranque con Windows». `Profeta_inicio.vbs` (carpeta Inicio de Windows) →
`nucleo/asistente/inicio_windows.cmd` (oculto; espera 60 s; si el 8796 ya escucha, no hace nada) →
`fab.py asistente --callado --no-abrir`, bitácora `nucleo/asistente/inicio_windows.log`. Arranca dormido, oyendo el Mic
WiFi; «Profeta» lo trae a la tele. `POST /api/traer` abre su pantalla en la tele como si lo llamaran por voz: lo usa la
skill `~/.claude/skills/profeta-tv` («abre el profeta tv»), que si no corre lo arranca en una pestaña de la terminal.
En reposo: 0 tokens y ~1,6 GB de la GPU (whisper); para un trabajo que necesite la GPU entera, apagarlo antes.


## El Profeta en el TELÉFONO (4-dic-2026, pedido de Edson)
«Una app para mi POCO X7 Pro para hablar en tiempo real con Claude desde cualquier lado.» Es el MISMO Profeta (corteza haiku,
investigador sonnet, hilos = sesiones de Claude Code): la app es otro cliente con su propio oído y su propia bocina.
- **Modelos:** contesta **Haiku** (primera frase en ~1-2 s, el más barato del plan: peso 0,2 vs Sonnet 0,6); lo que pide
  pensar va al investigador **Sonnet** (<<ENCARGO>>, 20 s-3 min) y el trabajo de verdad a una sesión de Claude Code
  (<<HILO>>, modelo por defecto). Mientras investigan, la plática sigue y el resultado se cuenta al llegar.
- **App:** `nucleo/asistente/movil/` (Kotlin + Compose, mismo armado que Mic WiFi/Rayo; `JAVA_HOME=".../Android Studio/jbr"
  ./gradlew assembleRelease`, APK → `movil/Profeta.apk`, fuera de git, se manda por Rayo; NUNCA al dominio público).
  Servicio en primer plano: oye con la pantalla apagada, micrófono VOICE_COMMUNICATION con cancelación de eco (le hablas
  ENCIMA y se calla), detector de voz en el teléfono (solo viaja tu voz, PCM 16 kHz por frase), voz por la bocina o
  audífonos. Orbe (toca = hablar / callar), conversación, tarjetas de sesiones e investigaciones, pizarras con fotos,
  botón «Informe», escribir, silenciar.
- **Caminos:** en casa `ws://<pc>:8796/tel/ws` (la IP se busca sola en el wifi); fuera `wss://<túnel>/profeta/tel/ws` por la
  puerta (`panel_remoto.py` → `_profeta`/`_tunel_ws`, solo abre `/tel/ws` y `/m/`); el túnel de hoy se relee de
  `clicknbusiness.com.mx/fabrica/`.
- **Llave propia:** `nucleo/datos/asistente/telefono.json` (no es la del panel; solo abre al Profeta). Se empareja UNA vez en
  el wifi de la casa (`/tel/parear` se niega por la puerta, el túnel o 127.0.0.1). Revocar = borrar el archivo y reiniciar
  al Profeta (la app pide emparejar otra vez).
- **Servidor:** `nucleo/asistente/telefono.py` (mezcla `Telefono` de `Asistente`). Responde por donde le hablaron: frase del
  teléfono → la voz sale en el teléfono; frase en la sala → vuelve a la tele. Por el teléfono, dormido solo atiende si dices
  «Profeta» o tocas el orbe (en la calle no le contesta a cualquiera). Con Mic WiFi prendido en casa, la misma frase por la
  sala y por la app se atiende una vez. Si whisper en la GPU tarda > 5 s (renders), el teléfono usa whisper small en la CPU
  10 min.
- **Prueba:** banco con Profeta falso + puerta en el mismo proceso: 19/19 (llave, parear solo en la casa, WebSocket por la
  puerta, dormido/«Profeta», eco no corta, hablarle encima sí, duplicados, soltar la voz al desconectar).
- **Requisito:** el `claude` de la terminal con sesión (la corteza, el investigador y los hilos lo usan). Si el Profeta dice
  «mi mente está desconectada»: en una terminal `claude` y `/login`.

## Modo texto y memoria de las sesiones (4-dic-2026, pedido de Edson)
«Pienso hablar mucho contigo: rápido, sin costo y que sigas sabiendo lo de las sesiones de Claude.»
- **Modo texto:** si Edson ESCRIBE (app del teléfono o `/control`), el Profeta contesta escrito, sin ElevenLabs: el
  mensaje llega a la corteza con `[ESCRITO]`, cada frase va como `{"t":"dice","escrito":true}` (subtítulo en la tele,
  línea en `/control`, burbuja en el teléfono) y no hay rellenos. Todo lo que llegue después (encargos, hilos) sigue
  escrito hasta que vuelva a HABLAR; los avisos proactivos (`/api/aviso`) siguen por voz. Gasto = solo cupo del plan
  (Haiku). Probado: pregunta escrita → respuesta en 2 s, 0 caracteres de voz (`servidor.py: decir/decir_texto`,
  `oyo(..., escrito=True)`).
- **Memoria:** la corteza recibe al arrancar el índice `MEMORY.md` de Claude Code (decisiones y preferencias con fecha) y
  contesta con eso al momento. Lo que se habló en una sesión va por ENCARGO: el investigador tiene `--add-dir` a la
  carpeta `memory/` y `nucleo/asistente/memoria.py`:
  `buscar <palabras>` · `sesiones [n] [--desde]` · `ver <id> [--ultimos]` · `profeta [días]`. El índice
  (`nucleo/datos/asistente/sesiones_idx/`, ~7 MB, fuera de git) guarda solo los mensajes de Edson y el texto de Claude
  (sin herramientas ni subagentes, ahí podrían salir claves) de los ~540 historiales (~15 GB); se rehace la primera vez
  en ~40 s y luego solo lo que cambió, antes de cada consulta (búsqueda ≈ 0,5 s). Probado: «¿qué voz quedó para
  Warcraft y por qué?» → respuesta correcta con fecha en 21 s.
- Estrenar cambios: «Profeta, reiníciate», o matar `fab.py asistente` y volver a lanzarlo `--callado --no-abrir`.

## Escribirles a las sesiones de la app (4-dic-2026, pedido de Edson)
Además de sus hilos, el Profeta le pasa recados a las sesiones de Claude Code que Edson abrió en la app de la computadora:
«Profeta, dile a la sesión de Runa que use el diorama».
- La corteza ve en el bloque HILOS las «Sesiones ABIERTAS en la app» (`claude agents --json --all`, kind `interactive`) y
  pone `<<SESION_MENSAJE: nombre o parte | palabras de Edson>>`.
- `hilos.py: mensaje_sesion` lanza un `claude -p` con haiku de «cartero» (herramientas ToolSearch, ListAgents y SendMessage,
  el buzón entre sesiones de Claude Code): busca la sesión, entrega la carta (`CARTA`: son palabras de Edson vía el
  Profeta, nada irreversible sin su OK aquí, terminar con 1 a 3 frases) y contesta `ENVIADO`/`DUDA`/`NO`. Si varias encajan
  (p. ej. tres «Buenos días»), no manda nada y la corteza pregunta a cuál. ~13 s por envío, cupo del plan.
- La sesión queda vigilada (`vigiladas`): cuando pasa por «trabajando» y vuelve a «idle», su último texto llega a la corteza
  como `[LA SESIÓN … CONTESTÓ TU MENSAJE]` y el Profeta se lo cuenta a Edson. Si no lo toma en 30 min, se suelta.
- La sesión que recibe lo trata como mensaje de otra sesión: lo usa para su trabajo, pero puede pedir confirmación en su
  ventana para algo grande. No se detienen ni cierran sesiones de la app desde el Profeta.
- Probado: por `/api/texto`, «dile a la sesión del tono relajado que…» → entregado en 13 s; «la de Buenos días» → DUDA con
  las 3 candidatas, sin enviar.
