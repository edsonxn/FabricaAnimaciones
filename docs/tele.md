# La tele: avisos, avances y decisiones en el Google TV (4-nov-2026)

Pedido del usuario: «que la fábrica pueda enviar videos a la tele, avances, montajes… y yo poder tomar decisiones desde la
tele, con botones, mientras se reproduce el avance o cuando termine».

## Regla (el usuario, 4-nov-2026): PRIMERO LA TELE, si no, la voz
«Cuando cualquier avance necesite mi supervisión o quiera mostrarme algo de la fábrica, que lo mande a la televisión. Y si
no está disponible en la televisión, que me lo mande en voz como era antes.»
- **Disponible** = la tele contesta en el 8730 **y** `"pantalla": true` en `/estado` (en reposo el Chromecast sigue en la
  red, pero nadie lo vería). `tele.disponible()`; `FAB_SIN_TELE=1` hace como si no estuviera.
- **Avance, MASTER, montaje, hoja o algo que revisar** → `fab.py tele video <v> … --pregunta … --esperar 900` (en segundo
  plano) o `tele tablero` / `tele imagen`. Si la tele no está, el comando avisa por voz en la PC («Hay algo de <v> para que
  lo revises… míralo en el panel») y sale con **código 4**: entonces el avance se enseña por el panel/chat como antes.
- **Avisos** → `fab.py avisar "…"`: va a la tele (y ya NO suena en las bocinas); solo si la tele no está, habla la PC
  (ElevenLabs, respaldo voz de Windows). Registro en `panel_avisos/avisar_log.txt` («en la tele: …» o «dicho (…)»).
- Una decisión que llegó por la tele vale como respuesta del usuario para ESE punto (queda en `ESTADO.md` con `--video`).

### Regla (el usuario, 17-nov-2026): los VIDEOS van a la tele SOLO si él lo pide (todos los videos)
«No la mandes a la tele… esa regla quítala… en todos los videos, para ahorrar tiempo… solo si te lo pido que la mandes a la
tele lo haces.» Sustituye la del 5-nov-2026 (todo render a la tele solo y sin preguntar), que queda ANULADA.
- Ni avances, ni montajes, ni el MASTER se mandan por iniciativa propia; tampoco se ofrece. El MASTER pasa de `final` directo a
  `verificar` y a la subida.
- Cuando él lo pida: `fab.py tele video <v> [avance|master|montaje]`. Un MASTER de > 1 GB la tele lo corta (WinError 10054,
  cod_villanos 17-nov): mandar una copia 720p (`ffmpeg -vf scale=1280:-2 -crf 27`) con `tele video <ruta.mp4>`.
- Avisos (`fab.py avisar`) y decisiones sin video siguen yendo a la tele como antes.

## Skill global «avisar-y-decidir» (4-nov-2026, CUALQUIER proyecto)
Pedido del usuario: todo aviso, información, imagen, video o decisión → a la tele si la está viendo (pantalla prendida);
si no, por las bocinas. `C:\Users\jaire\.claude\skills\avisar-y-decidir\SKILL.md` (los skills `avisar-por-voz` y
`avisar-por-tv` remiten a él). Se llama por ruta absoluta `python C:\FabricaAnimaciones\fab.py tele …` desde cualquier
cwd: `fab.py` pasa la carpeta de origen en `FAB_CWD` y las rutas relativas se leen desde ahí; fuera de la fábrica los
textos del respaldo por voz son genéricos («te lo dejo en la computadora», con la pregunta y sus opciones).
- **Decisiones**: `tele preguntar … --esperar 900` en segundo plano Y la misma pregunta en el chat; gana lo primero. Si
  contesta en el chat → `tele cerrar`: la app (1.261104.1317+) marca «cerrada» la pregunta quitada sin contestar y la
  espera de la PC suelta en segundos con código 3.
- `tele disponible` imprime sí/no (código 0/4). `preguntar --video <ruta.mp4>` acepta un archivo suelto.
- Probado el 4-nov desde `D:\Escaner`: disponible (sí; no con `FAB_SIN_TELE=1`), aviso, pregunta contestada en la tele
  (`RESPUESTA: Sí`) y pregunta cerrada desde la PC (código 3 en 3 s).
- Respaldo cuando la tele no está = **bocinas de la PC**, no WhatsApp (confirmado por el usuario el 4-nov-2026).

**17-dic-2026: avisos de la tele APAGADOS** (Edson: «apaga las notificaciones de render y profeta de la tele»): `nucleo/datos/tele.json` → `"espejo_avisar": false` = `fab.py avisar` no manda nada a la tele (ni carrusel ni mini Profeta; suena solo en las bocinas de la PC) y el Profeta (`acciones._avisos_tele()`) guarda sus avisos y no anuncia renders (salvo `urgente`). Volver a prenderlos = `true` (se lee en cada aviso, sin reiniciar).

## Niveles, bandeja, sala de revisión y tablero (4-nov-2026, tarde)
Pedido del usuario: «controlar el nivel de notificaciones en la tele, por capas, y no molestar para ver una película»;
«revisar los videos marcando momentos con el control»; «cuando no use la tele, la fábrica y CNB como protector».
- **Modo de la tele** (lo elige él en Puente TV › Avisos; `fab.py tele modo` lo lee o cambia): 🔔 Todo · ⭐ Normal (por
  defecto) · 🚨 Solo urgentes · 🌙 No molestar (hasta que lo quite / 2 h / mañana 8:00; «urgentes en la esquinita» opcional).
  Cada aviso trae `nivel` (urgente | importante | info) y `origen` (fabrica | cnb | claude | puente) y la tele decide:
  **completo** (pausa + robot), **banner** (esquina, sin pausar, 8 s) o **bandeja** (en silencio). Tabla en `Ajustes.kt`
  (y copia en `tele._entrega_probable`, para no pedir voz a ElevenLabs si no va a sonar). Por origen: normal / más bajito /
  silencio. `fab.py avisar` manda `importante` (= banner en Normal). **Bandeja = no se repite en las bocinas.**
- **Preguntas** salen en Todo y Normal; en los otros modos quedan en la bandeja y `tele preguntar`/`revisar` salen con
  **código 5 (POSPUESTA)**: preguntar en el chat. No se sube el video si va a posponerse.
- **Sala de revisión**: `fab.py tele revisar <v> [avance|master|montaje] [--esperar 3600]` o `--archivo x.mp4`. En la
  tele: OK pausa, ◀ ▶ 10 s, ▼ marca (Error, Audio, Imagen, Texto, Cortar, Me gusta), ▲ lista (saltar/borrar), Atrás o el
  final = resumen con veredicto. Deja `videos/<v>/revision/REVISION_<fecha>.md` + `marca_*.jpg` (un cuadro por marca)
  y una línea en `ESTADO.md`. Si no se esperó: `tele revisar-resultado <id> <v>`.
- **Tablero** (protector de pantalla): `Tablero` (DreamService) en la tele con la página que manda la PC por
  `POST /tablero {"url"}` (servidor `D:\PuenteTV\tablero`, puerto 8741). Puesto por ADB el 4-nov:
  `settings put secure screensaver_components com.puente.tv/.Tablero` (antes: `com.google.android.apps.tv.dreamx/.service.Backdrop`;
  para volver al de Google, poner ese). Sin root no se puede forzar a arrancar: `fab.py tele tablero --vivo` lo abre a
  pantalla completa (Atrás sale). Sin página, respaldo con reloj y bandeja.
- **Sin protector mientras algo suena** (1.261104.1939, 4-nov noche): Xuper y otras apps reproducen sin pedir pantalla
  encendida y a los minutos entraba el protector. `PuenteService.mantenerDespierta()` revisa cada 20 s: si otra app está
  en PLAYING (sesión multimedia) o suena audio, y la tele está prendida, sostiene un wake lock de pantalla (vence en
  60 s, `ON_AFTER_RELEASE`). `/estado` → `"sin_protector": true` mientras lo sostiene.
- **CNB** (`C:\CNB\scratch\alarma.py`): los avisos del vigilante van primero a la tele con `origen: cnb` y la voz de la tele
  (no ElevenLabs); cliente = importante, señal de compra/pago/precio = urgente, respuesta automática = info.
- API nueva: `GET/POST /modo`, `GET /bandeja`, `POST /bandeja?accion=vistos|vaciar`, `GET/POST /tablero`,
  `POST /tablero/ver`, `POST /pregunta` con `"modo":"revision"` (la respuesta trae `marcas[]`); `/estado` agrega `modo`,
  `no_molestar_hasta`, `bandeja`, `tablero`, `tablero_activo`.

## Piezas
- **Tele**: Google TV «Cuarto Zyan y Edson» (Chromecast con Google TV, 192.168.0.187) con la app **Puente TV**
  (`D:\PuenteTV\tv`, Kotlin). Servidor HTTP en el **8730**; la PC la encuentra sola por UDP en el 8731 («PUENTE?»).
  Encima de lo que se vea dibuja un robot que habla, pausa YouTube/Netflix y lo reanuda al terminar.
- **App de la PC** `D:\PuenteTV\pc` (PuenteTV.exe, bandeja): ventana para mandar avisos a mano y **actualiza la tele sola**.
- **Fábrica**: `nucleo/tele.py` (`python fab.py tele …`) le habla a la tele DIRECTO (no necesita PuenteTV.exe); la voz sale
  de ElevenLabs (Alberto Rodríguez, `eleven_v4_turbo`, cuentas de `tts_eleven`, caché `panel_avisos/tele_*.mp3`); sin
  saldo, habla la voz de la tele. IP recordada en `nucleo/datos/tele.json`.

## Comandos
```
python fab.py tele                                   ¿está la tele? qué se ve, permisos, espejo
python fab.py tele disponible                        sí/no (código 0/4): contesta y la pantalla está prendida
python fab.py tele aviso "texto" --titulo T --estilo info|importante|urgente|listo [--no-pausar] [--sin-voz]
python fab.py tele video <v> [avance|master|montaje|escena <id>]     sin nada = lo más nuevo (MASTER > AVANCE_ligero > AVANCE > montaje)
python fab.py tele video <v> avance --pregunta "¿Lo subo?" --opciones "Sí, súbelo|Rehacer el gancho|Después" --momento final --esperar 900
python fab.py tele preguntar "¿Qué tema sigue?" --opciones "A|B|C" --mensaje "…" [--video <v>|<ruta.mp4>] --esperar 900
python fab.py tele tablero                           foto de los videos en curso (canal, etapa, voz/mezcla/MASTER/YouTube, qué sigue)
python fab.py tele imagen hoja.jpg --segundos 15 --titulo "Hoja del gancho"
python fab.py tele respuestas | cerrar
```
- **montaje** = el «🎞 Montaje» del panel hecho video: cada escena de `timeline.json` (escena fluida o borrador de
  `fab.py <v> montaje`, negro si falta) a su duración, en orden, con `audio/final.wav` (o la voz) encima →
  `previews/montaje/_tele.mp4` 720p (se rehace solo si algo cambió). Así el usuario lo ve con audio, como pide la regla.
- **Preguntas**: `--momento final` = ve el video entero (OK pausa, ◀ ▶ 10 s, Atrás salta a la pregunta) y al final el robot
  dice la pregunta con botones + «Ver otra vez»; `durante`/`siempre` = barra abajo con ⏪ ⏯ ⏩ y los botones mientras se ve.
  Atrás en la pregunta = «después» (estado `cerrada`); sin respuesta en 15 min se cierra sola.
- **Respuesta**: `--esperar N` bloquea y devuelve código 0 con `RESPUESTA: <opción>` (3 = sin respuesta). Lánzalo en
  segundo plano (`run_in_background`) y sigue trabajando: la notificación llega cuando el usuario contesta. Queda en
  `nucleo/datos/tele_respuestas.jsonl` y, con `--video <v>`, una línea `- tele: … → **opción**` al final de su `ESTADO.md`.
- **`fab.py avisar`** manda el aviso a la tele si está disponible y entonces no suena en la PC (`"espejo_avisar"` en
  `nucleo/datos/tele.json`; `"pausar_avisos": true` = pausa lo que se ve, elegido por el usuario el 4-nov-2026).

## Cuándo usarla (Claude)
- Avance o MASTER listo para revisión → `tele video <v> avance --pregunta … --esperar 900` en segundo plano además del aviso.
- Decisiones cortas (tema, subir sí/no, qué rehacer): 2-4 opciones de 1-4 palabras; nunca preguntas abiertas.
- No saturar: una pregunta a la vez (se encolan), nada de madrugada, nada por detalles menores.
- Videos > ~700 MB tardan en subir por wifi: preferir `*_AVANCE_ligero.mp4` o el montaje.

## API de la tele (para otras herramientas)
`GET /estado` · `POST /aviso` (JSON: titulo, mensaje, estilo, pausar, audio_b64, voz_tv, duracion) ·
`POST /video?nombre=x.mp4` (binario) o JSON `{"url"}` · `POST /imagen?segundos=&titulo=` ·
`POST /archivo?nombre=x.mp4` → `{"archivo":"archivo_0.mp4"}` · `POST /pregunta` (JSON: id, titulo, mensaje, opciones[],
estilo, momento, archivo, audio_b64, voz_tv, espera) · `GET /respuesta?id=` → `{estado: pendiente|mostrando|respondida|cerrada,
opcion, indice}` · `GET /respuestas` · `POST /cerrar[?todo=1]` · `POST /control?accion=pausar|reanudar` · `POST /actualizar` (APK).
2-dic-2026 (el Profeta): `POST /abrir` JSON `{url}` (YouTube → app de YouTube de la tele) o `{paquete}` (lanza esa app) ·
`POST /inicio` (pantalla de inicio) · `/aviso` con `estilo: "profeta"` = mini Profeta en la esquina (con `audio_b64`).

## Cambiar la app de la tele
`cd D:\PuenteTV\tv` → `JAVA_HOME="/c/Program Files/Android/Android Studio/jbr" ./gradlew assembleRelease` → copiar
`app\build\outputs\apk\release\app-release.apk` a **`D:\PuenteTV\PuenteTV.apk`**: PuenteTV.exe ve el cambio y se lo manda;
la tele se instala sola en ~15 s (`GET /estado` → `version` nueva). No actualizar mientras la tele muestra una pregunta
(la app se reinicia y la pregunta se pierde).

- **«La obra» en la vista 1 del tablero (19-nov-2026, pedido del usuario):** `D:\PuenteTV	ablero	v.html` abre
  `/v2/obra?tele=1` en lugar del robotaller (chip, pestaña y nombre = «La obra»); `servidor.py` (8741) deja pasar `/v2/obra`,
  `/api/v2/obra`, `/v2/obra/(img|sonido)/…` (incluye los sprites de aldeanos `ald_<anim>_<n>.png`) y
  `/media/<v>/(previews|salida)/…`. Respaldos `servidor.py.bak_obra`, `tv.html.bak_obra`. Detalle en `docs/panel.md`
  § «Vista «La obra»». **fps sin medir** (19-nov): `medir_fps.sh` necesita ADB y la tele no lo aceptaba
  (`adb connect 192.168.0.187:5555` rechazado, mDNS sin servicios); al reactivar la depuración inalámbrica en la tele,
  `bash D:/PuenteTV/tablero/medir_fps.sh "tv?vista=1"` (el robotaller daba ~32).
- **App «La obra» (`com.puente.obra`, 19-nov-2026, pedido del usuario):** abre «La obra» a pantalla completa cuando se quiera, sin
  esperar al protector. App aparte de Puente TV (fuente `D:\PuenteTV\obra`, APK `D:\PuenteTV\LaObra.apk`, banner con el taller).
  Siempre en vivo desde la PC por el 8741 (`/v2/obra?tele=1&son=1&menu=1&res=2`); encuentra sola a la PC (Puente TV →
  última IP → barrido de la red); indicador «conectado a la PC» / «buscando la PC…»; reintento cada 10 s; recarga cada 3 h.
  Control: ◀ ▶ proyectos, ▲ ▼ acercar, OK menú (proyectos, recursos del proyecto, cámara a mano, silenciar), ⏯ silenciar,
  Atrás cerrar/salir. **fps medidos** con `dumpsys gfxinfo com.puente.obra`: ~54 a res 2 (nítido), ~58 a res 1. No se
  actualiza sola: cada cambio va por ADB (`adb install -r`). ADB re-vinculado el 19-nov (la tele lo había olvidado; puerto de
  conexión por `adb mdns services`). Detalle: `D:\PuenteTV\obra\LEEME.md`.
- **fps de «La obra» con el ocio de Flow (19-nov-2026, 15:40):** app `com.puente.obra` (`am start -S -n com.puente.obra/.MainActivity`,
  ADB `192.168.0.187:37341`), `dumpsys gfxinfo com.puente.obra` tras `reset` + 60 s: 2698 cuadros ≈ **45 fps**, 26 % con
  tirones, p50 25 ms, p90 38 ms (GPU p50 10 ms). Los 54-55 de antes eran con UNA obra (ahora 2). Las burbujas no eran (49d59d0: pintadas una vez, sigue 45,7 fps, GPU p50 10 ms → CPU/compositor); revisar por bloques qué cuesta
  (tintas nuevas a canvas reducido, burbujas «z»/«…» con texto cada cuadro, 10 aldeanos y 2 obras en pantalla).

## Carrusel (9-dic-2026, pedido del usuario)
«Un carrusel en la tele, fondo negro, vistoso, adictivo, con buenos sonidos, que vaya mostrando el avance de las sesiones de
Claude y de los videos; configurar cuánto dura cada giro; que el Profeta platique cómo va todo y un resumen cuando yo
quiera, controlando el gasto de ElevenLabs con un aproximado por hora; y que mientras esté en pantalla los avisos no salgan.»
- **Piezas:** `nucleo/carrusel.py` (datos, voz, costo, silencio de avisos; rutas en `panel_v2.py` → se recarga sin reiniciar
  el panel) · `nucleo/carrusel.html` (la página, 1920×1080 escalada; sonidos sintetizados con WebAudio, sin archivos) ·
  app **Carrusel** `com.puente.carrusel` (`D:\PuenteTV\carrusel`, clon de «La obra»; APK `D:\PuenteTV\Carrusel.apk`) ·
  proxy del tablero 8741 (rutas `/v2/carrusel` y `/api/v2/carrusel*` en `FAB_EXACTAS`; respaldo `servidor.py.bak_carrusel`).
- **Comandos:** `fab.py carrusel tele | cerrar | pc | instalar | estado | costo | config clave=valor… | apagar`. Skill global
  `carrusel-tv` («activa el carrusel»). Buenos días lo abre solo si la tele está prendida y sin reproducir nada.
- **Giros:** Hoy (contadores, racha de días estrenando, fin de la fila) · Sesiones de Claude (de `/api/v2/maquina`: estado,
  paso del plan, qué hace ahora) · La fila de la máquina (corriendo con ETA, esperando turno con cuánto llevan, Gantt hasta
  que todo termina) · un giro por video en obra (vistazos con Ken Burns, % con delta desde la última vez, materiales,
  cuenta atrás a la salida) · Lo que salió hoy (MASTER del día + subidas; fanfarria y confeti cuando sale uno nuevo) ·
  Próximos estrenos (8 días: programados, en obra y huecos) · Uso de Claude · Avisos guardados (solo si hay).
- **Voz:** el Profeta (`nucleo/asistente/voz.py`, caché por texto, gasto en `nucleo/datos/asistente/gasto.jsonl` con origen
  `carrusel_giro`/`carrusel_resumen`). Horas y minutos se dicen redondeados a 5 min para que el texto cambie poco y la
  caché salga gratis. Ajustes (`nucleo/datos/carrusel/config.json`; en la tele con ▲): duración del giro, voz sí/no,
  narrar «solo si cambió» / siempre / nunca, 1 de cada N giros, resumen cada X min (al abrir, primero el resumen), horario,
  **tope MXN por hora** (lo nuevo calla al pasarlo; lo repetido siempre suena), sonidos, música, volumen. El menú muestra
  el costo estimado por hora (fracción de texto nuevo medida en las últimas 3 h; 0,04 US$ por 1 000 caracteres, 18 MXN/US$).
  Con 15 s y «solo si cambió» + resumen cada 30 min ≈ 2,5 MXN/h.
- **Avisos con el carrusel en pantalla:** «activo» = latido de la app (cada 20 s, `?tele=1`) de < 45 s. `tele.aviso`,
  `fab.py avisar` (`espejo_avisar`) y el Profeta (`acciones.avisar`, toma efecto al reiniciarlo) los guardan en
  `nucleo/datos/carrusel/avisos.jsonl` y salen en la cinta y en el giro «Avisos guardados». Además la tele pasa a
  «no molestar» en tramos de 8 min (cubre CNB y lo que llegue directo a Puente TV); al salir de la app (`onStop` →
  `/api/v2/carrusel/salir`) o sin latido 45 s (vigía de 15 s en el panel) se devuelve el modo que tenía; si él ya lo tenía
  en silencio, no se toca. Probado el 9-dic: todo → silencio → aviso guardado → todo. Límite: Puente TV no deja quitar
  «urgentes en la esquinita» por `/modo`; un URGENTE que llegue directo a la tele (CNB) aún sale en la esquina.
- **En la tele (9-dic, corregido tras verlo):** (1) el WebView da innerWidth 1920 al arrancar y luego 960 sin «resize»:
  la escena salía al doble, cortada en la esquina → `escalar()` mide `clientWidth`/`visualViewport` y re-mide cada 1 s
  (el latido guarda `pantalla` = «escW x escH x innerW x innerH x dpr»; en la tele: 960x540x960x540x2). (2) La voz por
  WebAudio (`createMediaElementSource`) se quebraba como la del Profeta el 2-dic → suena por `<audio>` normal y WebAudio
  solo decodifica una copia para la envolvente del orbe; en la tele se dibuja a ~24 cuadros y el fondo a media resolución.
- **Pausa, línea de tiempo y explorador (9-dic, 2.º pedido):** OK = pausa: la píldora «⏸ en pausa» va abajo con las
  demás y el giro se queda pero se pone al día cada 10 s (sin repetir la animación de entrada: clases `quieto`/`fijo`).
  Giro **«Línea de tiempo de cada video»** (`lineas`): una pista por video con lo hecho (bloques de `historial.jsonl` de
  la Máquina, mismos tipos juntos), lo que corre (rayado), la cola punteada con su hora de arranque, marcas de «fila lista»,
  «100 %» y «sale»; el ritmo (%/h) se mide con `nucleo/datos/carrusel/avance.jsonl` (el % de cada video cada 10 min; da
  «midiendo ritmo…» los primeros 20 min). **▼ = «Ir a…»**: *Clips del Atlas* (`videos/*/atlas/render|final/*.mp4`, lo
  último primero; en el visor siguen solos al terminar) · *Explorar un video* (en obra primero y los 40 movidos más
  recientes → grupos: salida, atlas, Voces en orden del guion con su texto, medios, previews, pegatinas, audio…; imágenes,
  videos y voces se ven/oyen en la tele) · *Ajustes*. Datos por `/api/v2/carrusel?ver=atlas|videos|explorar&video=`
  (la ruta que el tablero ya deja pasar) y los archivos por `/v2/archivo`, `/v2/mini`, `/v2/oir` del panel. En el
  visor: ◀ ▶ anterior/siguiente · OK pausa · ▲▼ o ⏪⏩ 10 s · Atrás volver. Mientras se explora, el carrusel se pausa y
  calla la música.
- **Explorador sin huecos (9-dic, 3.er pedido):** si `salida/` no tiene MASTER, la primera tarjeta dice por qué:
  *en camino* (la Máquina lo rehace: paso, %, hora; el usuario abrió Fallout 4 entre las 16:49 y las 17:19, mientras `final`
  lo rehacía, y no vio nada), *borrado del disco* (subido, con su id; `limpiar --publicados` borra los MASTER públicos) o
  *sin MASTER todavía*; si existe `_video_previo.mp4` se puede ver como «MASTER anterior». Portada de cada video:
  miniatura → otra imagen de salida → un cuadro del MASTER → la preview más reciente (antes, sin miniatura de Flow = 📁).
  Título: si `guion.py` trae aún «Título del video», el panel y el carrusel usan el encabezado del `ESTADO.md`; y
  `fab.py nuevo <v> --titulo "…"` lo escribe al crear (sin él, avisa). Ojo: ver el MASTER en la tele lo deja abierto y
  `final` se niega a reemplazarlo (mensaje «El MASTER está abierto…»): salir del visor antes de rehacerlo.
- **Proyectos sin canal (13-dic, el usuario: «agrega el proyecto al carrusel»):** `nucleo/datos/carrusel/proyectos.json` =
  `[{video, titulo, canal, progreso 0-1, etapa, vistazos: [globs dentro de la carpeta]}]` → un giro «video» más (después de
  los de obra) y primero en *Explorar un video*; `panel_v2._car` acepta esas carpetas aunque no tengan `guion.py`, para que
  `/v2/mini|archivo` sirvan sus cuadros. Primero: `_ref_forsaken` (estudio del Kit Atlas). Quitarlo = sacarlo de la lista.
- **Pruebas fuera (18-dic, el usuario: «hay videos que eran prueba… ya solo estorban»):** `proyectos.json` quedó vacío (los 4
  estudios del Kit Atlas: `_ref_forsaken`, `_atlas_tes_modelos`, `_atlas_fo_modelos`, `_atlas_minecraft`; copia en
  `proyectos_retirados_18dic.json`); *Clips del Atlas* salta las carpetas que empiezan con `_`; y
  `nucleo/datos/carrusel/ocultos.json` = lista de videos que no salen ni en *Explorar* ni en *Clips del Atlas* (tele y cel;
  hoy: `curso_cielo_azul`, la demo del curso). Esconder otro = añadir su carpeta a esa lista.
- **App del CELULAR (10-dic):** «Fábrica» (`com.puente.carrusel.cel`, `D:\PuenteTV\carrusel_cel`, APK
  `D:\PuenteTV\CarruselCel.apk`, por Rayo o `fab.py cel instalar`): **desde la v2 (10-dic, tarde) es NATIVA (Compose)**, porque la página dentro de una WebView se sentía lenta y con controles de tele: lee la misma API (`/api/v2/carrusel`, `?ver=videos|atlas|explorar`, `/voz`, `/config`, `/costo`); 4 pestañas (En vivo = carrusel que sigue al dedo con pestañas, ⏯ avance solo y 🔊 Profeta bajo pedido · Videos = buscador → carpetas → visor con zoom/video/voces y descarga · Atlas seguido · Ajustes compartidos con la tele); en horizontal riel lateral; si truena guarda el error y ofrece la versión web de antes (`WebActivity`, copia en `_web_v1/`). La v1 era la misma página con `?movil=1` = tacto (deslizar ◀ ▶
  giro, ▼ «Ir a…», ▲ ajustes, tocar = barra ☰ ⏯ 🔇 ⚙ ↩; explorador con toque y arrastre; visor: tocar pausa, deslizar
  cambia, bajar cierra), gira sola (10-dic: `fullUser`; parado el escenario pasa a 1080x1920 con `html.vert` y menos columnas por giro, explorador a 2), arranca CALLADA y no late (no silencia los avisos de la tele). Fuera de casa entra sola
  por `https://clicknbusiness.com.mx/carrusel/` (panel remoto: túnel ngrok + puerta; clave de `panel_remoto.json` metida en la
  APK al compilar) y vuelve al wifi en cuanto la PC contesta. Vinculado el 10-dic (POCO rodin, Android 16): el puerto de
  conexión no siempre sale por mDNS → `cel conectar` lo busca en la IP (30000-50000). Instalar = tocar «Instalar» en el cel.
  **Arranca con Windows** (10-dic, pedido del usuario): Inicio → `Fabrica_cel_remoto.vbs` = `pythonw nucleo/cel.py vigilar
  --con-puerta`: reconecta el cel cada 60 s (barrido de puertos cada 5 min, solo si contesta ping) y cada 15 min corre
  `fab.py panel --remoto` (reusa puerta y túnel; si murieron los levanta y resube el dominio). Registro
  `nucleo/datos/cel/vigia.log`. Quitarlo = borrar el .vbs. **Guardián del panel (12-dic):** cada 60 s pide la portada de 127.0.0.1:8765 (20 s de plazo); 3 fallos seguidos (caído o ahogado: ese día llevaba 2 días con el puerto abierto, 26 s la portada y > 90 s el carrusel) → cierra SOLO el `panel.py` de ese puerto y lo relanza con pythonw (`cel.reiniciar_panel`).
  El cel por adb wifi: `python fab.py cel` (estado · conectar · vigilar · vincular · espacio · apps · desinstalar --si ·
  cache --si · instalar · captura; detalle en `nucleo/cel.py`).
- **Instalar apps de la casa sin ADB (9-dic):** Puente TV 1.261209.1437 acepta `POST /actualizar?otra=1` con el APK de
  otra app; Android pide «Instalar» en la tele una vez. (ADB inalámbrico estaba «offline»: la tele olvidó la llave.)
