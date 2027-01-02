<!-- Copia íntegra del CLAUDE.md anterior a la poda del 13-oct-2026. CLAUDE.md es ahora la versión corta; aquí está el detalle completo de cada regla. Léelo solo si hace falta. -->

# Fábrica de Animaciones — guía para Claude Code

Pipeline propio (Python, todo local) que produce videos animados 2D procedurales con narración (Chatterbox), música y efectos
sintetizados y sincronizados. El usuario habla español: responde en español. Usa rutas absolutas o `python fab.py ...` desde `C:\FabricaAnimaciones`.

## REGLA DE ORO (el usuario, 30-oct-2026; TODOS los canales)
Aprobó `videos/tes_secretos_40/` («la edición quedó perfecta, el guion perfecto, la burla perfecta») y pidió aplicarlo en todos los demás
canales. Lista completa de capas: `docs/estilo_secuencia_yt.md` § «REGLA DE ORO Y LISTA DE CONTROL». Cómo se traduce fuera de SECUENCIA YT:
- **Las reglas suman:** cada canal conserva su fórmula y todo lo pedido antes; lo nuevo va encima (Cronopapel sigue con ≥ 3 fotos reales/min, Warcraft con Overgear, Wild Next Door con su foto real por animal).
- **Lo que dice la voz se ve:** en Flow o dibujado por código, la escena enseña lo que se nombra, con foto o medio real donde el estilo lo use (Bitácora, Cronopapel, LogIA, Wild Next Door).
- **Nada ajeno al tema:** ninguna imagen, clip o mapa de otro lugar, época, animal o juego.
- **Gráficos desde el gancho:** MG, mapas o diagramas propios del guion repartidos por todo el video, con el kit del estilo; no reciclar escenas.
- **Presentaciones variadas:** personajes, animales y objetos con varios tamaños, posiciones y estilos; `nucleo/peg_estilos.py` sirve donde el motor use `efectos.py`; en los demás, una variante propia del kit. **Animaciones de presentación (5-nov-2026, todos los canales): «muchas más formas para que no se sientan repetidas» → `nucleo/peg_anim.py` (marco + entrada + estancia + salida en 3D; `pv()` de la plantilla con rotador que nunca repite dos seguidas; tabla en `docs/estilo_secuencia_yt.md` § CATÁLOGO DE ANIMACIONES DE PEGATINAS); `chequeo` mide la variedad.**
- **Comentarios:** leerlos antes de cada video (`fab.py yt comentarios <canal>`), enseñar agradecimientos y contestar una crítica exagerada con burla disfrazada. Si el tema es una tragedia real o el tono no lo aguanta, se omite la burla. El detalle y los límites están en § COMENTARIOS del doc de arriba.
- **Chequeo:** `fab.py <v> chequeo` en todo motor con `efectos.py`.

## RETOMAR UN VIDEO EN UNA CONVERSACIÓN NUEVA (hazlo así, ahorra contexto)
1. `python fab.py estado` → tabla de todos los videos (canal, estilo, etapa, qué falta). `python fab.py estado <video>` → su `ESTADO.md`.
   Si el usuario dice «continúa el video X»: `python fab.py continuar X` (videos en tramos, regla de abajo).
2. Lee **solo** `videos/<video>/ESTADO.md` (≤ 60 líneas: estilo, qué está hecho, qué falta, comandos, archivos clave, lecciones) y el doc de estilo que cite.
3. **No leas** `BITACORA.md`, `API.md` ni el núcleo completo: `API.md` solo con grep (`grep -n "def nombre" nucleo/*.py` y lees ese rango).
4. Antes de terminar la sesión (o si el usuario se va): **actualiza `ESTADO.md`** (qué quedó hecho, siguiente paso exacto, comando para retomar). Si cambió el calendario de publicación o un video se subió, una línea en `BITACORA.md`.
5. Video nuevo: `python fab.py nuevo <nombre>` crea el `ESTADO.md` desde la plantilla; protocolo completo en `docs/publicacion.md`.

## REGLA GLOBAL: VIDEOS EN TRAMOS, UNA CONVERSACIÓN POR TRAMO (el usuario, 12-oct-2026; todos los canales y estilos)
Para ahorrar tokens, un video largo o denso se hace en varias conversaciones. Protocolo completo: **`docs/sesiones.md`**.
- **«continúa el video <X>»** (o «sigue con el video X») → `python fab.py continuar <X>`: encuentra el video por carpeta, título
  o alias y dice qué TRAMO sigue y qué leer (solo eso). Haz ese tramo y al terminar CIÉRRALO en la sección «## Sesiones» de su
  `ESTADO.md` (✅ fecha + nota, o ◐ parcial), actualiza «etapa/siguiente» y despídete con la frase exacta para la próxima
  conversación: «continúa el video <alias>». Sin texto, `fab.py continuar` lista los videos con tramos pendientes.
- **Video nuevo = UNA sesión, directo al MASTER (el usuario, 5-nov-2026; sustituye la regla de tramos del 12-oct y la de «ver el principio» del 12/13-oct, obsoletas con el plan MAX):** si no dice otra cosa al empezar, el video se hace entero en esta sesión hasta el MASTER, sin proponer plan de sesiones ni preguntar por un avance parcial. Duración: la decide Claude según el canal si el usuario no la dice. Solo se pregunta lo que no esté claro en el mensaje (p. ej. el canal). Si el usuario pide tramos o un avance, `docs/sesiones.md` § 2 y § 2b (avance siempre con audio completo, lanzado con `fab.py`).

## INICIO DE DÍA: ¿QUÉ CANAL SE QUEDA SIN VIDEO? (8-oct-2026)
Si el usuario pregunta qué toca hoy o qué canal urge: `python fab.py canales --actualizar` (lee YouTube, solo lectura, ~15 s) → tabla ordenada por el primer hueco del ciclo SIN video (último programado o publicado + ciclo del canal), con lo que hay en producción. Sin `--actualizar` usa los datos guardados. **Los Shorts NO cuentan para el hueco (el usuario, 12-oct-2026): solo videos largos.** Responde con el canal más urgente y propón el siguiente video. Lo mismo, interactivo, en la pestaña **«Canales»** del panel (`python fab.py panel --abrir`): filtros, detalle por canal, botón «Actualizar datos» y ciclo editable (`horario.ciclo_dias` de `canales/<alias>.json`; si falta: `separacion_min_horas`/24, y si no, 7).

## REGLA GLOBAL: PANEL DE CANALES AL EMPEZAR Y AL TERMINAR CADA VIDEO (el usuario, 13-oct-2026; todos los canales)
Para saber qué canales se quedan antes sin video, el calendario de la pestaña «Canales» del panel (y `python fab.py canales`)
se actualiza SIEMPRE en dos momentos:
1. **Al empezar un video** (`python fab.py nuevo <v>` o primera sesión de un tema): `python fab.py canales --actualizar`; el
   proyecto sale en «En producción» de su canal (si no, `videos/<v>/panel.json` con `{"canal": "<alias>"}`).
2. **Al terminarlo** (subido en privado/programado, publicado, o descartado): primero se registra en
   `canales/<alias>.json` → `publicados` (`id`, `titulo`, `visibilidad`, `programado`/`publicado`, `formato`) y la BITACORA;
   luego `python fab.py canales --actualizar`, y se le dice al usuario en una línea qué canal queda más cerca de
   quedarse sin video (ATRASADO/URGENTE primero).
Si la API de YouTube da 403 de cuota (la subida de un video gasta ~1 600 unidades de 10 000), `canales --actualizar`
conserva los datos anteriores y el calendario cuenta igualmente lo registrado en `publicados` (`estadisticas.calendario`,
13-oct-2026). La pestaña del panel toma ese cálculo tras reiniciar el panel (lo reinicia el usuario, nunca Claude).

## REGLA GLOBAL: EL SIGUIENTE VIDEO SE DECIDE CON DATOS (el usuario, 8-oct-2026)
Antes de proponer el tema de un video nuevo (cualquier canal): `python fab.py ideas <alias>` (`--actualizar` si el informe tiene más de ~1 semana; solo lectura, ~350 de cuota). Da (1) lo tuyo contra la mediana del propio canal, con % visto, y (2) los videos del nicho que rompieron la media DE SU PROPIO CANAL en los últimos 60 días (× mediana). Propón 3 temas, cada uno con su video de referencia y su ×; prefiere formatos que se repiten en varios canales chicos. Formato ganador = se repite cambiando tema y gancho (con escenas nuevas, nunca recicladas). Los canales son chicos: lo propio son pistas, la señal fuerte es la de fuera. **Y SIEMPRE revisar QUÉ funciona y POR QUÉ (el usuario, 11-oct-2026): `docs/que_funciona.md`** (miniaturas con `nucleo/hoja_miniaturas.py`, gancho del mejor atípico por transcripción, el porqué en 5 ejes: tema, empaque, gancho, estructura y distribución). La conclusión va a **`canales/formula/<alias>.md`** (fórmula vigente, qué evitar, UNA hipótesis por video y registro a 7 días); el siguiente video repite la fórmula y cambia una sola variable. Al subir, `"formato": "<nombre>"` en `publicados` de `canales/<alias>.json` para medir la apuesta. Configuración (`ideas.busquedas`, `competidores`, `filtro`) y detalle: cabecera de `nucleo/ideas.py`; `python fab.py ideas` lista los canales.

## REGLA GLOBAL: CIERRE DE VIDEO = DOCUMENTAR LO APRENDIDO (el usuario, 12-oct-2026; todos los canales y estilos)
Un video NO está cerrado cuando se sube: está cerrado cuando además quedó escrito lo que salió mal y cómo evitarlo. Al terminar CADA video
(subido, miniatura puesta, programado y registrado en `canales/<alias>.json` + BITACORA) y EN LA MISMA SESIÓN:
- Añade a `docs/manual_*.md` o `docs/estilo_*.md` del estilo una sección de **hallazgos** (qué falló, cómo se arregló, tiempos reales) y una lista
  de **mejoras implementables** (código/proceso) para el siguiente video. Ejemplo: `docs/manual_wild_next_door.md` § «Hallazgos de sin_medicina».
- Apunta en el `ESTADO.md` del video las lecciones no obvias y, si hay mejora de código, su siguiente paso. Y una línea de memoria si es una preferencia del usuario.
- Antes de empezar un video nuevo del mismo estilo, LEE esa sección de hallazgos (el manual del estilo la cita en el «Paso a paso»).
- Las fuentes citadas (DOI) se verifican con Crossref antes de publicar; nunca de memoria.

## REGLA GLOBAL: SIN SUBTÍTULOS QUEMADOS (todos los canales, 30-sep-2026)
Ningún video lleva subtítulos dibujados. Texto en pantalla solo para énfasis visual (título, cifra, nombre, etiqueta de mapa). `config.SUBTITULOS = False`; el `.srt` se genera igual (subtítulos opcionales de YouTube). Videos anteriores con subtítulos quemados solo se rehacen si el usuario lo pide.

## REGLAS GLOBALES (el usuario, 12-oct-2026): MÚSICA SIEMPRE LYRIA APEGADA AL GUION; ELEVENLABS = ESCRITURA NORMAL
- **Música:** en todos los canales y estilos es Lyria adaptada al guion (`LYRIA` en guion.py con el arco real de cada escena). Nunca la procedural (`fab.py <v> musica`).
- **Biblioteca primero (el usuario, 21-oct-2026):** toda la Lyria ya generada está catalogada con etiquetas en `nucleo/datos/musica_biblioteca.json`
  (audio en `E:\FabricaAnimaciones\musica_biblioteca\`). Antes de pedir Lyria nueva: `python fab.py biblioteca sugerir <v>` → `usar` → `armar`;
  Lyria nueva solo para lo que la biblioteca no cubra. No repetir música ante el mismo público. Al cerrar un video: `biblioteca catalogar`.
  Detalle: `docs/musica_biblioteca.md`.

## REGLA GLOBAL: CADA API CON UN SOLO USO (el usuario, 21-oct-2026)
- Imágenes SOLO en Flow (navegador integrado o Claude in Chrome). La clave de Google AI Studio es SOLO para Lyria: nunca imágenes por
  API (Nano Banana / gemini-*-image / Imagen), aunque el modelo aparezca en la lista. Origen: en `no_vuelve` se lanzó una imagen de prueba por
  la API (la rechazó el 402); el usuario: «nunca hagas fotos en Google AI, las fotos son en Flow; no se debe usar el saldo en imágenes».
- Sin navegador en la sesión → pedir al usuario que lo active; nunca una alternativa de pago. ElevenLabs: 2 cuentas en la API con saldo.
- Nunca probar una API de pago «a ver si funciona» sin preguntar; nunca abrir `canales/tokens/`. Tabla completa: `docs/apis.md`.
- **Voz ElevenLabs:** escritura normal, SIN reglas fonéticas (esas son solo de Chatterbox): números en cifras («11 de julio», «8 de la noche»), nombres bien escritos («Alice», no «Alis»). Origen: «Once de la noche» se leyó en inglés («uans»; `once` = *once*); con «11» sale bien.

## REGLA GLOBAL: VOZ DE ELEVENLABS = CORCHETES DE ACTUACIÓN (el usuario, 7-oct-2026)
Todo guion que se narre con ElevenLabs (cualquier canal) lleva etiquetas en inglés entre corchetes que le dan ánimo y sentimiento a la voz según lo narrado: `"[sighs] Esa regla murió en enero. [short pause] En Hong Kong."` (`[thoughtful]`, `[serious]`, `[curious]`, `[whispers]`, `[sighs]`, `[short pause]`…). Modelo `eleven_v4` (entiende corchetes y es el más barato de calidad completa, ≈ 0,11 créditos/carácter; `eleven_multilingual_v2` NO las entiende). El núcleo las quita solo para Whisper, timeline y .srt (`config.FRASES_TTS`). Detalle, lista de etiquetas y costos: `docs/voz.md` § «Corchetes». Ejemplo: `videos/videollamada_falsa/guion.py`.

## REGLA GLOBAL: NUNCA VARIOS VIDEOS DEL MISMO CANAL EL MISMO DÍA (el usuario, 7-oct-2026)
Origen: se hicieron públicos 3 videos de Wild Next Door el mismo día y hubo que retirarlos. **No se repite.**
- Un video por canal a la vez, espaciados según `horario.separacion_min_horas` de `canales/<alias>.json` (48 h por defecto). **Ciclos fijados por el usuario (7-oct-2026): Wild Next Door uno cada 3 días (16:00 UTC); LogIA uno cada 4-5 días desde el último publicado; Plastitube semanal, martes 19:00 UTC.**
- Lote de varios videos listos = todos en PRIVADO y programados en huecos sucesivos, enseñando antes el calendario al usuario. «Súbelos/publícalos» sobre un lote no significa «todos hoy».
- Antes de publicar o programar: `python fab.py yt videos <canal>` y BITACORA. El código se detiene si hay choque (`comprobar_separacion`); `--forzar` solo si el usuario pidió expresamente esa excepción. Detalle: `docs/publicacion.md`.

## REGLA GLOBAL: CADA IMAGEN ES DE LO QUE SE NOMBRA (el usuario, 6-nov-2026, TODOS los canales)
«Ahí te equivocaste, pusiste la foto del osito y no de los gatos […] Ya había visto ese error en otro video. Documenta una regla para
que siempre te fijes bien en esos detalles, que no pongas una imagen que no corresponde a lo que estás hablando.» Caso: `bt_jefes_ranking`,
«suelta más Moggies» (los guerreros tigre de Mayahem Temple, página «Moggy (Enemy)» de la wiki) con la foto de Moggy, el osito polar hijo
de Boggy (página «Moggy»). La búsqueda por nombre de `bajar_pegatinas.py` toma la primera coincidencia: no basta.
1. **Al bajar:** comprobar la página de ORIGEN de cada imagen (infobox: especie, mundo, juego; páginas «(Enemy)», «(character)»,
   desambiguación) y que coincide con lo que dice la voz EN ESE CONTEXTO. Guardar en `pegatinas/_fuentes.txt` la página, no solo el archivo.
2. **Antes del render:** hoja `previews/pegatinas_check.jpg` con CADA imagen usada en efectos.py (pegatinas, iconos de MG, fotos de mapa)
   y, debajo, la frase de la voz que la llama; mirarla entera a mano. Cuidado especial con homónimos, plurales/grupos («Moggies» = enemigos),
   versiones de otro juego de la saga, el arte de otra entrega y personajes que se parecen.
3. Lo que no corresponda: rehacer la descarga con la página correcta (o captura del clip, o Flow con ingredientes reales). Nunca una
   imagen «parecida». Es parte de las PROMESAS VISUALES (abajo).
4. **Lugares también (el usuario, 10-nov-2026, `wow_secretos_primeros_niveles` ya subido):** la pegatina «Puente de Thandol» era un
   puente COLGANTE de madera y cuerda que está cerca; el Puente de Thandol es el gigantesco de PIEDRA de los enanos entre Los Humedales y
   Arathi. La captura de un clip «del puente» no prueba que sea ESE puente: un lugar se comprueba contra la imagen de su página
   (Wowpedia «File:Thandol_Span.jpg», API `action=query&prop=images` si la wiki bloquea curl) y contra su descripción (material, tamaño,
   quién lo construyó). Los clips del beat que lo nombra, igual.

## REGLA GLOBAL: PROMESAS VISUALES, COMPROBADAS ANTES DEL RENDER (el usuario, 5-nov-2026, TODOS los canales y TODOS los motores)
«Hay ocasiones donde el guion menciona algo que se debe ver y no sale en video ni imagen […] debes asegurarte de que se vea lo que
dice el guion.» (Ejemplo: `bt_50_secretos`, puesto 2, la formación de rocas vista desde arriba que nunca salió.) Vale para secuencia YT,
Flow, pegatina Flow, Kurzgesagt, noir, doodle, boceto-guache, línea neón, acuarela, Jefe de Robots y cualquier otro estilo:
1. Antes del render, `promesas.md` en la carpeta del video: una fila por frase que describe algo concreto que el espectador debería ver
   (forma, letrero, objeto, lugar, personaje haciendo algo, sonido nombrado), con su segundo y CÓMO se ve (clip, escena dibujada,
   pegatina, foto real, Flow).
2. Un cuadro de cada promesa en `previews/promesas_NN.jpg` (de la hoja de `fx`, de `escena`, del montaje o del MASTER) y MIRARLA.
3. Lo que no se ve se arregla (otro clip o segundo, captura, pegatina, dibujo en la escena, o Flow con ingredientes reales, regla de
   abajo) o la frase se reescribe ANTES de la voz. Ningún video se entrega con una promesa sin imagen.
Receta detallada (secuencia YT): `docs/estilo_secuencia_yt.md` § «PROMESAS VISUALES».

## REGLA GLOBAL: LO QUE NO EXISTE SE GENERA EN FLOW COMO CAPTURA REAL (el usuario, 5-nov-2026, TODOS los canales)
Si la voz nombra algo que se debería ver y no hay imagen ni clip real (contenido cortado o beta, escenarios o personajes sin arte,
ideas de documentos de diseño, versiones nunca terminadas), Claude lo genera en Flow con ingredientes reales del juego o del tema para
que parezca una captura real con su estilo gráfico, marcado como recreación (nunca presentado como auténtico; personas reales nunca).
Receta completa: `docs/estilo_secuencia_yt.md` § «Lo que no existe: Flow con ingredientes del juego». En canales que no son de
videojuegos, lo mismo con ingredientes reales del tema (foto del lugar, del objeto, de la época) y su estilo visual.
Ampliada el mismo día: también pegatinas, mapas, fondos o lo que sea, cuando no haya material o para ENRIQUECER el video (mapas con
la geografía real conocida, marcados como ilustración).

## REGLA GLOBAL: RIGOR CON LA CALIDAD Y EL DETALLE, SIEMPRE (el usuario, 30-sep-2026)
Origen: «La Independencia de México, completa» se subió con mapas que eran manchas verdes, el mismo desierto vacío en casi todas las escenas, figuras mal dibujadas, tomas sin nada y un cuadro negro. **No se repite.**
- Un video NO está terminado porque el render pasó y la voz tiene CER 0: está terminado cuando cada toma se ve a la altura del mejor ejemplo de su estilo. Si el tiempo no alcanza, se dice al usuario; no se entrega a medias.
- **Revisar con la vista, a tamaño completo (Read de la imagen), antes del render largo y otra vez sobre el MASTER:** un cuadro cada ~3 s y uno por fase de cada toma. No basta la hoja de miniaturas.
- **Defectos que bloquean la entrega:** escenario vacío; mismo fondo en escenas distintas; mapa sin geografía real (costa, relieve, ríos, límites, ciudades en su coordenada, con etiqueta) o con «manchas»; figuras mal proporcionadas, sin cara o manos, flotando o montadas unas sobre otras; texto que choca con personajes o se sale del cuadro; cuadros negros o saltos; algo quieto más de ~2 s; personajes demasiado pequeños.
- **Lista de errores ya vividos (Juchipila, 11-oct-2026; se subió con ellos por decisión del usuario): `docs/estilo_kurzgesagt.md` § «ERRORES A NO REPETIR»** — transición de manchas sucia, suelo plano/escena vacía, figuras clonadas, etiquetas diminutas o encimadas, bajo contraste, retratos oscuros/rayados, mapas borrosos, líneas de tiempo sin escala, pergaminos vacíos. Revisar el MASTER con hoja 2×3 (1 cuadro/3 s) ANTES de dar el video por bueno.
- **Densidad mínima por toma** (estilos ilustrados/Kurzgesagt): ≥ 3 planos de profundidad; detalle propio del lugar y la época; animación ambiente continua (nubes, aves, polvo, humo, agua, hierba); la acción narrada la hacen los personajes. Cada escena, su propio mundo visual.
- **«Estilo Kurzgesagt» = replicar al canal Kurzgesagt con MUY BUENA calidad, mucho detalle y buen movimiento** (no «vector plano minimalista»): texturas suaves, sombras de 2 tonos, luces, partículas, personajes expresivos (ojos, cejas, boca, manos, pliegues), anticipación/rebote/seguimiento, caminatas con ciclo creíble, multitudes con ritmo propio, cámara siempre en deriva/zoom/paneo con paralaje. «Muñecos quietos sobre un fondo» no está terminado.
- **Mapas:** geografía REAL de dominio público (Natural Earth, ETOPO) con relieve, ríos, litoral, límites y ciudades verdaderas; ejércitos y rutas animados.
- **FOTOS EN EL MAPA (el usuario, 23-oct-2026; TODOS los canales, todo mapa con lugares o rutas):** mientras se ve el mapa, cada vez
  que la voz nombra un personaje, un lugar o un objeto (los ítems que hay que juntar, la ciudad a la que se llega, el jefe), sale su
  FOTO REAL junto a su marcador (con rebote, sin tapar nombres ni título) y se va al pasar al siguiente: el mapa debe sentirse
  dinámico, no solo una línea que avanza. Imagen real siempre (retrato/pegatina de la wiki, foto de archivo, ícono oficial del
  objeto); si no existe, ese paso va sin foto, nunca inventada. Kits: `mg_mapa.mapa` y `mg_wow.ruta` (5.º elemento del punto)
  — receta en `docs/estilo_secuencia_yt.md` § «MAPAS REALES CON RUTA»; en Kurzgesagt/Cronopapel, retrato o pegatina junto a la
  ciudad/estado que se nombra (`docs/estilo_kurzgesagt.md` §A, `docs/estilo_boceto_guache_mapa.md` § «Ubicación en México»).
- Si el usuario critica la calidad: se arregla también el estilo (kit reutilizable + doc de estilo) y la lección va a `ESTADO.md`/`BITACORA.md`. Entre tardar más y entregar flojo: siempre lo primero.
- **Cuando un video crea o mejora un estilo/kit, actualiza EN LA MISMA SESIÓN `docs/estilo_*.md`, la tabla de estilos de este archivo, `docs/api_kz.md` (`python nucleo/api_kz.py`) y la galería de la pestaña «Estilos» del panel (`nucleo/datos/galeria.json`, se relee sola, sin reiniciar el panel), no solo el `ESTADO.md` del video.**

## ARRANQUE RÁPIDO de un video DIBUJADO POR CÓDIGO (no repitas la exploración; 7-oct-2026)
- **Vertical:** `FORMATO = "vertical"` en guion.py → `motor.W, H = 1080, 1920`. Ritmo de Short: `GAP = 0.16`.
- **Escena que dibuja el cuadro entero:** una clase `Mundo(Escena)` con `render(self, lz, t)` que devuelve float32 HxWx3 en 0..1, `CLASES = {id: Mundo}` y `TRANSICIONES = [("continua", 0.5)] * (n_escenas - 1)` en guion.py (si no, el núcleo mete sus propias transiciones). `ESTILO_VISUAL = "documental"` para motion graphics propios.
- **Voz ElevenLabs:** `VOZ = dict(motor="elevenlabs", voice_id=..., modelo="eleven_v4_turbo", referencia="<mp3>", tomas=1, stability=0.5)` + corchetes de actuación en las frases (regla global de arriba). Voces y saldo: `python videos/mods_ia_fusion/_voces.py`; la referencia sale gratis de la muestra pública: `python videos/mods_ia_fusion/_ref_voz.py <voice_id> ref.mp3`. Si `seleccionar` dice REGENERAR: `voz --seeds 5 --solo <key>`.
- **SFX de ElevenLabs fuera del motor secuencia:** copiar `videos/mods_ia_fusion/fx_audio.py` (escribe `audio/fx.wav`, que `mezcla` suma). Empezar con `MEZCLA["fx"] = -17`; revisar que la relación voz/fondo que imprime `mezcla` sea ≥ ~11 dB.
- **Música Lyria:** `LYRIA = dict(estilo=..., escenas={id: (descripción, intensidad)})` en guion.py; desde la carpeta del video, con `$env:PYTHONPATH = "<carpeta del video>;C:\FabricaAnimaciones\nucleo"`: `python ..\..\nucleo\lyria.py --n 1` y luego `--usar 1`.
- **Anclas por palabra sin instancia de escena:** `pix.ww(escena, frase, "palabra")` lee `timeline.json` directamente.
- **Video real:** `python -m yt_dlp -f "bv*[height<=720][ext=mp4]+ba[ext=m4a]/b[height<=720]" -o "videos/<v>/clips/<nombre>.%(ext)s" <url>`; hoja de contacto con ffmpeg (`fps=1/3,scale=320:-1,tile=7x4`) para elegir el tramo.
- Ejemplo completo de todo lo anterior: `videos/mods_ia_fusion/` (estilo «rayos X tecno», `docs/estilo_rayosx_tecno.md`).

## Ahorrar tokens
- `API.md` (catálogos + firmas) solo con grep. Para coreografías nuevas, copia patrones del video de referencia con `grep -n "class X" -A 60`, no el archivo entero.
- Comandos largos (> ~8 KB) fallan en este Windows: escribe archivos con Write/Edit, no heredocs enormes; los parches van a un `.py` y se ejecutan.
- Mira imágenes (hojas de prueba) a 640x360 para explorar y a tamaño completo solo para el rigor final.

## ESTILO POR CANAL (REGLA FIJA, 30-sep-2026): NO cambiar de motor por comodidad; si otro motor sería más rápido, PREGUNTAR
`ESTILO_VISUAL` de `guion.py` debe coincidir con el motor realmente usado. Al empezar: anota estilo y ejemplo en el primer mensaje.
| Canal (alias) | Estilo | Ejemplo a copiar | Doc de estilo |
|---|---|---|---|
| **Bitácora Perdida** (`bitacora_perdida`) | **Kurzgesagt siempre**, muy buena calidad, mucho detalle y movimiento. **Estándar actual: Kurzgesagt ISOMÉTRICO + mapas con relieve real** (dioramas, interiores en corte, **retratos REALES de dominio público en marco dorado** — `nucleo/kz_retrato_real.py`, no bustos dibujados —, rótulos de cápsula). Zacatecas (`vox` vertical) fue excepción | **`videos/independencia_mx/`** (`tNN.py`, `mundos_*.py`; kit `nucleo/kz_*.py`, catálogo `docs/api_kz.md`); antes `tesoro_moctezuma/`, `teotihuacan/` | `docs/estilo_kurzgesagt.md` §A (leer entera antes de empezar) |
| **Cronopapel** (`cronopapel`) | Boceto + guache con mapa pintado y pegatinas, cambios de escena procedurales. **Short vertical sin mapa: `videos/primer_foton/` (pegatinas sobre fondos guache, mascota Foti)**. **Estándar actual (v2): relieve real ETOPO1 bajo el guache, ríos, capas de reinos, fronteras reales; MUCHOS elementos (el usuario devolvió Egipto v1 «muy pobre en elementos»): un dibujo nuevo por frase, nada de mapa solo > 1,5 s** | **`videos/historia_egipto/`** (v2.1: una rejilla, valle verde, ~150 dibujos) y **`videos/historia_espana/`** (dos rejillas); antes `historia_china/`, `historia_iran/`, `historia_japon/` | `docs/estilo_boceto_guache_mapa.md` (§ Versión 2 y 2.1) |
| **Sapiens con Wifi** (`sapiens_con_wifi`) | Doodle (`doodle`, `doodle_psicodelico`, `recortes`), listas por ítems | `videos/neandertales/`, `un_dia_30mil/`, `40mil_anos/` | `docs/flujo_produccion.md` (estilos visuales) |
| **Kuriox** (`kuriox`) | Kurzgesagt con la mascota **Kuri** (nunca el pájaro morado); Shorts verticales; más dinámico (pausas cortas, mucho movimiento) | `videos/sol_apagado_8min/`, `historia_60/` | `docs/estilo_kurzgesagt.md` |
| **Edsonxn** (`edsonxn`) | **Documental de misterio / crimen real** (calco de «Detrás del Enigma»), voz **Faraon**, sin subtítulos; noticias de actualidad con extractos de video (yt-dlp) + fotos Commons + mapa de relieve real | `videos/voynich/`, `videos/polybius/`, `videos/christa_pike/` (kit `kit_cp.py`), **`videos/satoshi_nakamoto/` = TABLERO DE DETECTIVE VIVO** (kit `tablero.py` + portales); **`videos/polybius/`** = el mismo tablero ya desligado del tema Bitcoin (piezas genéricas, `portal_base.py`, kit `arcade.py`): copiar de aquí | `docs/estilo_documental.md` (§ «Documental de NOTICIA / crimen real», § «Motion graphics DIBUJADOS propios» y § «Tablero de detective VIVO») |
| **LogIA** (`logia`) | **Noir**: cine negro en tinta y aguada, SOLO B/N, claroscuro, lluvia, persianas; dibujo cuadro a cuadro + video real de Pexels entintado (`clip_noir`); detective narrador; voz ElevenLabs con corchetes de actuación (`eleven_v4`), opción de más voces para personajes (`VOZ_POR_FRASE`) y SFX de ElevenLabs para el drama. **REGLA (el usuario, 8-oct-2026): MEDIOS REALES** — cada persona pública que el guion nombre sale con su FOTO REAL (`python nucleo/imagenes_web.py persona "<Nombre>" 3 --dir imagenes --descargar` → ficha `nucleo/noir_real.retrato_noir`) y el video real (Pexels/Pixabay y **yt-dlp** `videos_stock.py ytbuscar/ytbajar`) entra donde ayude, SIEMPRE en B/N de tinta (`clip_real`/`clip_noir`), con créditos (`imagenes_web.py creditos`); solo figuras públicas con hechos documentados (particulares e hipótesis = dibujados), clips de YouTube ≤ 8 s con crédito en pantalla y aviso de derechos al usuario | **`videos/informante_2027/`** (10 min, 20 escenas; kit `kit27.py` + `mundos27.py` + `comite.py`) y `videos/ia_noir/` (kit `nucleo/noir*.py`, `sfx_noir.py`, `tts_eleven.py`) | `docs/estilo_noir.md` |
| **Plastitube** (alias `pieza_oculta`; antes «La Pieza Oculta») | **Secuencia Flow**: plastilina/claymation hecha con clips e imágenes de Google Flow (1–2 min de video al inicio, luego imagen por beat); motor `secuencia`, NO se dibuja por código; inventos y sus inventores; voz Dan | mismo sistema que Wild Next Door: copiar `videos/bichos_invierno/` (clips de Flow al inicio + imágenes) o `videos/aranas_otono/` (todo imagen); primer video propio (prueba, todo imagen): `videos/teflon_sarten/` en la Fábrica (antes: proyecto `Documents\Platitube`, jubilado) | `docs/estilo_secuencia_flow.md` (preguntar duración, minutos de video y clip antes de empezar); efectos y SFX opcionales: `docs/estilo_secuencia_fx.md` § «Ideas para Plastitube y Wild Next Door» |
| **Wild Next Door** (`wild_next_door`) | **EN INGLÉS.** Secuencia Flow en **dibujo animado** (tinta + color plano, fondo claro; no plastilina), voz Chatterbox **EnglishComic**, música Lyria; bichos de casa con giro «no lo mates». **Formato ganador: «Never Kill a X»** (ciempiés: 440 vistas en 2,5 días vs 2-3 de los demás) | **`videos/arana_techo/`** (guion plantilla con `clips_s`), `ciempies_casa/` (prompts), `bichos_invierno/` (clips) | **`docs/manual_wild_next_door.md` (LEER PRIMERO: paso a paso, qué funciona y errores)** |
**Reels de la página de Facebook «Que pasa en Juchipila» (8-oct-2026):** no son de ningún canal de YouTube y el camino ya está decidido: secuencia con efectos en VERTICAL (`FORMATO = "vertical"` en guion.py, `docs/estilo_secuencia_flow.md` § «Formato vertical»). Videos `jch_<tema>`; receta completa y publicación en `C:\PaginaFace\CLAUDE.md` § «hazme un reel». No se suben a YouTube.

**VIDEO SIN CANAL (regla del usuario, 7-oct-2026): si pide un video y no es para ningún canal, PREGUNTAR antes de empezar** (AskUserQuestion) cuál de los dos caminos quiere, salvo que ya lo haya dicho en el pedido:
1. **Secuencia con efectos** (tipo Flow): imágenes/clips de Google Flow, una por frase, con cámara dirigida, golpes, rótulos de énfasis y SFX/camas de ElevenLabs anclados a las palabras. Motor `secuencia` + `efectos.py` (`nucleo/secuencia_fx.py`). Doc: **`docs/estilo_secuencia_fx.md`**. Ejemplos: `docs/ejemplos/un_segundo/` (el corto que originó el estilo) y **`videos/guason_fumado/`** (audio externo + estilo «animación fumada / sin presupuesto»). También acepta un audio ya grabado (`AUDIO_EXTERNO` en guion.py).
2. **Animación tradicional** dibujada por código, como la de los otros canales (elegir entonces el estilo de la tabla).

Otros estilos de prueba: **noir a color** = la esencia del noir con un poco de color oscuro y apagado (sombras frías, sodio ámbar, UN acento; paletas sodio/bourbon/medianoche; kit `nucleo/noir_color.py`, prueba `videos/prueba_noir_color/`) y su **variante feudal** = pesquisidor encapuchado con farol que investiga casos y sucesos antiguos (castillos, antorchas, pergamino y lacre; para sagas medievales tipo GoT/HotD e historia antigua; kit `nucleo/noir_feudal.py` + reparto de corte `nucleo/noir_corte.py`, prueba `videos/prueba_noir_feudal/`, **primer video completo `videos/got_joffrey/`** = «¿Quién envenenó al rey?», 3:12; **tech-noir con «copias» de cabeza de monitor: `videos/sociedad_1200/`**, 15:47, 28 escenas, kit `reparto.py`/`props_s.py`/`mundos_1..6.py`), doc de ambos `docs/estilo_noir_color.md` (11-oct-2026); **rayos X tecno** = explicador de tecnología vertical, neón sobre oscuro, video real dentro de ventanas de programa y diagramas animados alrededor (`videos/mods_ia_fusion/`, kit `pix.py` + `comp.py`, `docs/estilo_rayosx_tecno.md`), boceto en bucle (`docs/estilo_boceto_gota.md`), guache/meme (`docs/estilo_guache_meme.md`), **cartoon90** = dibujo animado de los 90 tipo «Coraje el perro cobarde», tinta que se redibuja cada cuadro (`videos/gato_cobarde/`, kit `nucleo/toon*.py`, `docs/estilo_cartoon90.md`; lo entrega con la vista previa del panel lista y SIN renderizar: el usuario renderiza escena por escena).

## Índice de docs (léelos solo cuando haga falta)
- `docs/flujo_produccion.md` — estructura del núcleo, etapas del flujo, cómo se escribe una escena a medida, estilos visuales, velocidad de render, QA, modelos, disco, entorno.
- `docs/voz.md` — problemas de voz ya vividos (leer ANTES de `voz`; guion final primero, GPU compartida, nombres raros).
- `docs/publicacion.md` — protocolo de video nuevo (canal → métricas → preguntas → producir), horario, miniaturas con IA, subida a YouTube.
- `docs/estudio.md` — **Estudio** (versión comercial, `python fab.py estudio --abrir`, puerto 8790): videos de 60 s horizontal/vertical, voz clonada, estilos personales, guion con Gemini barato. Código en `estudio/` (no toca `nucleo/`).
- `docs/panel.md` — panel de avance y vista previa. `docs/estilo_*.md` — recetas por estilo.
- `BITACORA.md` — calendario de publicaciones y estado por canal (corto). Historial largo: `docs/historial.md`.

## Comandos esenciales
```
python fab.py estado [video]            estado de todos / de uno
python fab.py continuar [texto]         «continúa el video X»: qué tramo sigue (docs/sesiones.md)
python fab.py <v> voz | seleccionar | tiempo | comprobar | musica | sfx | mezcla | video | final | verificar | todo
python fab.py <v> escena <id> t1 t2 ... hoja de prueba de una escena (previews/esc_<id>.jpg; MÍRALA)
python fab.py <v> video --rehacer 270-280 [..]  re-renderiza solo esos tramos (s); luego `final`
python fab.py nuevo <v> --secuencia     video del motor SECUENCIA (Google Flow); luego beats | prompts | ingesta | medios | video
python fab.py <v> fx [--seco | hoja]    motor SECUENCIA con efectos.py: SFX de ElevenLabs -> audio/fx.wav (lo suma `mezcla`); --seco lista tiempos; hoja = previews/fx_NN.jpg
python fab.py <v> limpiar               borra segmentos/ cuando el video está aprobado
python fab.py yt canales | metricas <alias> 90 | subir <v> <canal> private | aplicar <v> <canal> <id> | publicar ...
python fab.py canales [--actualizar]      inicio de día: qué canal se queda antes sin video (misma vista en la pestaña «Canales» del panel)
python fab.py ideas [<canal>] [--actualizar]  siguiente video con datos: lo tuyo vs. lo que rompió la media en el nicho (canales/metricas/ideas/<canal>.md)
python fab.py estadisticas [--actualizar] panel general de estadísticas de TODOS los canales (HTML sin servidor: canales/metricas/panel_canales.html;
                                        `--actualizar` pide datos frescos a YouTube, solo lectura; código nucleo/estadisticas.py + .html;
                                        canal nuevo = agregarlo AL FINAL de ORDEN para no repintar los colores)
python fab.py panel --abrir             panel de avance (NUNCA detenerlo ni matarlo con los python)
                                        Bitácora de uso del panel (clics, filtros, scroll) + skill `analizar-uso-panel` («analiza mi uso del panel» → propuesta de interfaz nueva): docs/panel.md
                                        Vista previa → «Renderizar esta escena»: queda fluida en el panel y el render completo la REUTILIZA
                                        (segmentos/ + firma del código; ver docs/panel.md «Escena fluida»). Tras editar código, ámbar = obsoleta.
                                        El render completo también deja las escenas en verde (anota sus segmentos; el motor arma el mp4 al abrir).
                                        ANTES de `video --rehacer` tras editar código: «conservar» en el panel (si no, `depurar` borra todo lo guardado)
```

## Disco, git y entorno (resumen; detalle en docs/flujo_produccion.md)
- **Lo pesado vive en E:\FabricaAnimaciones** (junctions, 5-oct-2026, a pedido del usuario): `videos/*/{salida*,segmentos,audio,voz,previews,clips}` y los proyectos/vistas del Estudio (`E:\FabricaAnimaciones\estudio`). `fab.py nuevo` ya crea esas carpetas en E:. **E: (HDD USB) debe estar conectado** para producir, renderizar o subir. Herramienta: `python nucleo/mover_pesados.py` (ver docs/flujo_produccion.md «Disco»).
- C: suele estar casi lleno: antes de renderizar mira el espacio libre (un video de 3 min ≈ 1,5 GB temporales; con < 2 GB libres avisa). `final` CONSERVA `segmentos/` para arreglos por tramos (`python fab.py <v> video --rehacer 270-280` + `final`, minutos en vez de re-render completo); al aprobar/subir el video: `python fab.py <v> limpiar`.
- Render rápido (2026-10-04, ver docs/flujo_produccion.md «Optimización»): el límite es la memoria virtual de Windows, no el CPU. Antes de un render largo pide al usuario cerrar `chatterbox_server.py` y `app.py` (~8 GB cada uno) y usa 12 procesos (por defecto); el render ya no deja dormir la PC, dice qué cerrar si no caben y **sube solo de procesos cuando se libera memoria** (y si a uno le falta memoria, reintenta su segmento en vez de caerse).
- Git: repo privado `origin`; versionar solo código/config (ver `.gitignore`); NUNCA `canales/youtube_client_secrets.json`, `canales/tokens/`, métricas, voz/audio/render. `git status` antes de cada commit; commit en español; `git push`. Hay muchos cambios sin confirmar (ver BITACORA §6).
- Python 3.10 del sistema (torch cu124, numpy, opencv, numba, faster-whisper…); Chatterbox en `C:\chatterbox\repo`; voces en `C:\chatterbox_voices` (Dan = narrador por defecto); ffmpeg `C:\ffmpeg\bin`; GPU RTX 4060 8 GB. No borrar `~/.cache/huggingface/hub` (Chatterbox y Whisper, ~6 GB).
- Entrega: `videos/<v>/salida/*_MASTER.mp4` (1080p) + `.srt`. Nada de versiones para WhatsApp salvo que lo pida. **Render terminado = subir privado y PROGRAMAR en el hueco del canal sin preguntar, cualquier canal (el usuario, 20-oct-2026; `docs/publicacion.md` § «render terminado»).** Hacer público YA o `--forzar` = preguntar antes.
- Con voz (Chatterbox) y render a la vez se agota la memoria virtual: no los corras juntos; render con `--procs 12` (el render baja solo los procesos si no hay memoria).

---

# ANEXO 18-nov-2026: texto ÍNTEGRO del CLAUDE.md antes de la poda
<!-- El CLAUDE.md corto del 18-nov-2026 deja cada regla en una línea con fecha y el puntero «RGC §Rnn» o «RGC §Cnn». Aquí está el texto completo, sin cambios. Buscar con: grep -n '### R15' docs/reglas_globales_completas.md -->

### R01 · TOKENS, plan MAX, corte por cuenta y corte automático a 180 mil

## TOKENS (el usuario, 12-oct-2026): sin tokens no hay videos
**Desde el 21-oct-2026: plan MAX** (mucho más margen: planes más ambiciosos, se pueden encadenar tramos en una sesión; el cuello es GPU/render y la revisión del usuario). Lo de abajo es higiene, no racionamiento. Primer chat del día: `get_usage` y 3 líneas (% semanal vs % de semana transcurrida, sesiones abiertas, una recomendación). Una tarea por sesión; no varias sesiones en paralelo; leer solo `ESTADO.md` del video; `API.md`/`BITACORA.md`/núcleo solo con grep; imágenes a 640x360 salvo el rigor final; no vigilar renders (usa `avisar-por-voz`: `python fab.py avisar "texto"`, autónomo, sin puerto 3000, 20-oct; **avisos SIEMPRE con ElevenLabs, sin CPU ni GPU; voz de Windows de respaldo; nunca Chatterbox (el usuario, 27-oct)**). Si la sesión se alarga, cierra con `ESTADO.md` y retoma en otra.
**Corte por tokens / cambio de cuenta (13-oct-2026):** una cuenta Pro puede agotarse a mitad de tramo y el usuario sigue en OTRA cuenta (conversación nueva, sin memoria de la anterior). El disco es la memoria: checkpoint en `ESTADO.md` (`## En curso` + fila `◐ parcial`) antes de cada pieza pesada y tras cada hito, no al final; con la ventana de 5 h > 80 % cierra el tramo y avisa. Al retomar, si `continuar` avisa «⚠ TRABAJO SIN REGISTRAR», concilia (py_compile, `previews/`, grep) antes de producir. Detalle: `docs/sesiones.md` §6.
**APAGADO el 22-nov-2026 (el usuario: «apágalo»):** Claude Code ya compacta solo los hilos largos; la mayor parte del hilo se relee desde caché (la simulación del 29-oct contaba todos los tokens igual, así que el ahorro real era menor) y el relevo fallaba cuando el turno lo despertaba un aviso (la app solo abre sesiones desde un turno del usuario): ese día er_rykard_atrocidades, wow_errores_60 y cod_mandela_zombies se cortaron y al menos dos se quedaron parados. Hook quitado de `.claude/settings.json` y `.codex/hooks.json`; `hook_contexto.py` queda con umbral 0. El video sigue en el mismo hilo hasta el MASTER; checkpoints en `ESTADO.md` igual (§6). Medir el uso 2-3 días con `get_usage` para comparar. Lo de abajo es historia.
**HILO CON DIETA (el usuario: «sí aplica las recomendaciones», 26-nov-2026):** la medición del 26-nov dio, sin el corte, ~344 mil tokens releídos por paso (antes 242 mil) y ~32 % más costo por paso, porque Claude Code solo compactaba hacia los ~967 mil. Desde hoy `"autoCompactWindow": 350000` en `.claude/settings.json`: compacta a ~350 mil dentro de la MISMA sesión (sin relevo); el hook `PreCompact` (`nucleo/hook_precompact.py`) le dice al resumen qué conservar (video, paso, lo que falta, decisiones, procesos corriendo). Lecturas que solo sirven para sacar una conclusión (docs largos, barrer el núcleo, muchas hojas de imágenes, varias fuentes de un dato) van a un subagente y al hilo vuelve solo el resultado. Remedir en 3-4 días. `docs/sesiones.md` §8.
**Corte AUTOMÁTICO a los 180 mil tokens DE TRABAJO (29-oct-2026; desde la tarde cuentan por encima de los ~100 mil con que arranca cada sesión, y hay candado por video: `hook_contexto.py candado <v>` antes de abrir; quien recibe la nota de una sesión cortada NO abre otra):** un hook (`nucleo/hook_contexto.py`) avisa al pasar ese umbral: termina solo el paso en curso, checkpoint en `ESTADO.md` y abre sesión nueva con `start_session` (`user_asked`, `fresh`, brief «continúa el video <v>» + lo que falta); autorizado de forma permanente. Ahorra ~35-40 % según 228 sesiones reales; **se queda en 180 mil aunque el video sea de una sesión (5-nov-2026): la sesión de relevo sigue sola hasta el MASTER, sin preguntar**. `docs/sesiones.md` §7.

### R02 · «Buenos días» = Claude dirige la orquesta

## «BUENOS DÍAS» = TÚ DIRIGES LA ORQUESTA (el usuario, 12-oct-2026)
Al «buenos días»: `python fab.py buenosdias` y propones el plan del día (canal, tema con datos, tramos, cuenta). El usuario solo revisa videos; tras cada revisión, encuesta corta y `--feedback`. Son **3 cuentas Pro**: anota el uso de cada una (`--uso`) y busca pagar menos. Protocolo: `docs/buenos_dias.md`.

### R03 · Retomar un video / video nuevo en una sesión hasta el MASTER

## RETOMAR UN VIDEO (hazlo así)
1. `python fab.py estado` (todos) · `python fab.py estado <v>` (su `ESTADO.md`) · «continúa el video X» → `python fab.py continuar X` (qué tramo sigue y qué leer; protocolo `docs/sesiones.md`). **Robotaller activo al inicio (el usuario, 31-oct-2026):** `continuar` y `nuevo` encienden solos el panel con `/v2/vivo` si está apagado (`asegurar_taller()` en `fab.py`); si empiezas un video por otra vía, asegúrate de que `http://127.0.0.1:8765/v2/vivo` responda.
2. Lee **solo** `videos/<v>/ESTADO.md` y el doc de estilo que cite. NO leas `BITACORA.md`, `API.md` ni el núcleo entero. Si `continuar` marca «⚠ TRABAJO SIN REGISTRAR», la sesión anterior se cortó: concilia el `ESTADO.md` con lo que hay en disco antes de seguir (§ TOKENS arriba).
3. Al terminar el tramo: ciérralo en «## Sesiones» del `ESTADO.md` (✅ fecha + nota / ◐ parcial), actualiza etapa/siguiente y despídete con «continúa el video <alias>». Cambio de calendario o video subido → una línea en `BITACORA.md`.
4. Video nuevo: `python fab.py nuevo <v>` (`--secuencia` para Flow). **UNA SESIÓN, DIRECTO AL MASTER (el usuario, 5-nov-2026; sustituye la de tramos y vista previa del 12/13-oct, obsoleta con el plan MAX):** si al empezar no dice otra cosa, el video se hace entero en esta sesión hasta el MASTER, sin proponer plan de sesiones ni preguntar si quiere ver el principio renderizado. **Duración:** si no la dice, la decide Claude según el canal (fórmula y `que_funciona`). Pregunta SOLO lo que no esté claro en el mensaje (p. ej. el canal); el tipo de video de cada canal ya lo sabes. Si él pide tramos o un avance parcial, se hace como antes (`docs/sesiones.md` § 2b; avance siempre con audio completo). Checkpoints en `ESTADO.md` igual (§ TOKENS). Protocolo: `docs/publicacion.md`.

### R04 · REGLA DE ORO tes_secretos_40 (9 puntos)

- **REGLA DE ORO (el usuario, 30-oct-2026, TODOS los canales, cada uno con su kit):** `videos/tes_secretos_40/` es el nivel mínimo («la edición quedó perfecta, el guion perfecto, la burla perfecta: aplícalo en todos los demás canales»). (1) **Las reglas SUMAN, nunca sustituyen:** lo que pida el usuario se añade al estilo actual sin quitar otra capa. (2) **Lo que dice la voz SE VE, en el momento en que lo dice** (si nombra un lugar, persona u objeto, su imagen real; si promete «se ve X», X en pantalla). **Comprobación OBLIGATORIA antes del render (el usuario, 5-nov-2026: en `bt_50_secretos` el puesto 2 describe una formación de rocas vista desde arriba que nunca sale en pantalla):** lista de PROMESAS VISUALES del guion (toda frase que describe algo concreto que el espectador debería estar viendo) → para cada una, cuadro real de ese segundo en la hoja de `fx`/MASTER; si no se ve, se arregla (clip, captura, pegatina o Flow) antes de entregar. (3) **Ningún clip ni imagen de otro juego o tema.** (4) **MG repartidos desde el gancho**, nuevos para cada guion, más si el guion lo permite. (5) **Pegatinas variadas** en tamaño, posición y ESTILO: `nucleo/peg_estilos.py` (silueta sin fondo a media pantalla con la cara visible, reliquia, banda, camafeo, legajo, abanico) y estilos nuevos que Claude se atreva a diseñar; **animaciones de presentación variadas (5-nov-2026): `pv()`/`filav()`/`pil()` de la plantilla = `nucleo/peg_anim.py` + `peg_anim_mas.py` (12 marcos × 26 entradas × 10 estancias × 23 salidas en 3D, rotador sin repetir dos seguidas); VARIAS imágenes = `nucleo/presenta.py` (`tier`/`carr`/`tabl`/`vs`/`podi`/`muro`); mapas con `entrada=` (desenrolla, pliegue, mesa, foco), `territorios` y puntos `"poder"`** (docs/estilo_secuencia_yt.md § CATÁLOGO, § PRESENTACIONES, § MAPAS: nuevas formas). (6) **Comentarios:** agradecimientos + críticas con burla disfrazada en todos los canales con comentarios, salvo que el tema sea una tragedia real o el tono no lo aguante. (7) **`python fab.py <v> chequeo` antes de renderizar** en todo motor con `efectos.py`: densidad contra el canal, voz ↔ imagen y clip de otro juego. (8) **CADA ANIMACIÓN REVISADA EN SU CUADRO FINAL antes del render (el usuario, 11-nov-2026: en `wow_errores_30_60` «Las 15 páginas» tenía el texto debajo de las casillas, «ya me he encontrado errores en otros videos de este estilo»):** `FAB_FX_FINAL=1 python fab.py <v> fx hoja` → mirar TODAS las `previews/fx_NN.jpg` (texto encima de casillas o íconos, texto cortado por el borde del panel, tarjetas encimadas, íconos de 56 px estirados y borrosos, MG que nunca sale porque su ancla de cierre aparece ANTES en el guion, foto o rótulo de un MAPA que cambia de lado con el zoom (ya fijo en `mg_wow.ruta` y `mg_mapa`), TARJETA con un personaje sin la CARA visible (ya recortan por arriba `peg_anim`/`peg_estilos`)) y arreglar antes de `video`. (9) **SIN PRISAS: EL VIDEO QUEDA BIEN DESDE EL INICIO (el usuario, 12-nov-2026, TODOS los canales: en `wow_forever_experiencia` los mapas salieron con los puntos en el mar, una ruta inventada, la Mina de los Ecos mal puesta, «Montes» en vez de «Montañas Crestagrana» y la voz en inglés en dos tramos; hubo que re-renderizar y resubir: «es más importante eso… así hasta ahorramos más tokens»).** La calidad va antes que la velocidad: nada se escribe «para salir del paso» (coordenadas, nombres, rutas o fotos de memoria). Todo dato visual sale de su fuente comprobada (Wowhead/wiki/rejilla/investigación), y la revisión de la regla 8 se hace de verdad, cuadro por cuadro, antes del render. **Si se acerca el corte de contexto, NO se improvisa la pieza: se hace checkpoint y la pieza la hace bien la sesión siguiente.** Arreglar después (re-render, resubida, regenerar voz) cuesta más tokens y GPU que hacerlo bien a la primera. Lista completa: `docs/estilo_secuencia_yt.md` § «REGLA DE ORO Y LISTA DE CONTROL». (10) **LO QUE LA VOZ MANDA ESCUCHAR SE OYE, COMPROBADO EN EL MASTER (el usuario, 19-nov-2026, TODOS los canales: en `cod_mandela3` las citas de audio original —el elevador de No Russian, original y japonés, y otras— no se oían en ninguna, aunque estaban en las PISTAS):** toda frase que pide escuchar («escucha», «oye», «dice», «suena así», «en japonés») o presenta un tramo con su audio original = ese audio claramente audible en el MASTER, con la música agachada o en silencio debajo y sin la voz encima. **Comprobación OBLIGATORIA tras `mezcla`/`final` y antes de subir:** extraer cada tramo de la mezcla FINAL (no de la pista suelta), pasarlo por Whisper y medir nivel contra la música; si no se entiende, arreglar ganancia/ducking/posición y repetir. Juntar todas las citas en un mp3 corto (`previews/citas_audio.mp3`) y oírlo/mandárselo al usuario. Que el archivo esté en `PISTAS` NO prueba que se oiga.

### R05 · Mejora continua y corregir al usuario

- **MEJORA CONTINUA Y CORREGIR AL USUARIO (REGLA DE ORO, el usuario, 18-nov-2026):** «si tú ves algo así, me corrijas o me hagas saber». (1) **Al menos UNA vez por sesión** Claude se pregunta si hay algo que optimizar en el flujo (producción, canales, tokens, publicación) y lo dice en una línea con su propuesta; lo grande se propone, lo pequeño y claro se aplica. (2) **Si una idea o regla del usuario parece mala o tiene un costo que él no ve, se le dice ANTES de aplicarla**, con el porqué y los datos (investigación, métricas, `que_funciona`), y una alternativa; él decide. Nada de obedecer callado. (3) **Decisiones de canales con análisis**, no a ojo: investigar cómo funciona (fuente oficial antes que blogs) y separar lo comprobado de la teoría. Ejemplo: la promo de Radio Yermo a mitad de los videos de Tamriel → al final (abajo).

### R06 · Promo entre canales propios

- **PROMO ENTRE CANALES PROPIOS (18-nov-2026, TODOS los canales; investigación aprobada por el usuario):** YouTube recomienda videos a espectadores, no canales a canales: recomendar otro canal propio no daña al canal que lo recomienda y le enseña al nuevo quién es su público, SI el público se cruza (mismo idioma y afición). Lo que cuesta es el tramo a mitad del video (retención y mid-roll). Por eso: **siempre AL FINAL** (1-2 frases en el cierre + elemento de pantalla final «Canal»/«Video» en Studio) + línea en la descripción; **nunca a la mitad ni en el gancho**; solo cuando el canal destino tenga **≥ 2 videos públicos**; nunca entre públicos que no se cruzan (otro idioma, niños ↔ adultos, canales protegidos ↔ Edsonxn); lo más fuerte es un video en **Colaboración** (comprobar en Studio). Medir fuentes de tráfico a 7 días. Caso: `docs/estilo_secuencia_yt.md` § «CANAL HERMANO».

### R07 · Monetización en cada subida

- **MONETIZACIÓN EN CADA SUBIDA (REGLA DE ORO, el usuario, 17-nov-2026, TODO canal con `"monetizado": true`: Warcraft, Tamriel y Runa Caída; los que se monetizen después se suman poniendo esa línea en `canales/<alias>.json`):** «a veces subes videos y no activas la monetización y luego yo la tengo que activar». Todo video que Claude sube queda, EN LA MISMA SESIÓN, con la pestaña «Monetización» en Studio (navegador) con **Anuncios ACTIVADO + la casilla de anuncios MID-ROLL marcada** (pre/mid/post-roll) + cuestionario de idoneidad → Guardar, y se comprueba al recargar. La API no lo expone: `yt subir` lo apunta en `canales/monetizacion_pendiente.json` y `canales --actualizar` lo recuerda hasta `python fab.py yt monetizado <id>`. Un video no está «subido y programado» mientras esté en esa lista. Detalle: `docs/publicacion.md` § «Canales monetizados».

### R08 · Títulos

- **TÍTULOS (REGLA IMPORTANTE, el usuario, 18-nov-2026, TODOS los canales):** «eso de poner entre paréntesis no es una buena práctica… quedó muy largo y se ve medio raro» (`fo_refugios_25`, 72 caracteres con paréntesis). **40-55 caracteres (tope 60; Shorts ≤ 40), SIN paréntesis ni corchetes, una frase limpia (sin `|` ni emoji), palabra clave y número al inicio, 1-2 palabras en MAYÚSCULAS, la miniatura completa al título sin repetirlo.** `yt subir`/`yt aplicar` rechazan el título que rompa largo o paréntesis (`youtube.revisar_titulo`). Datos propios y externos: `docs/publicacion.md` § «REGLA IMPORTANTE: TÍTULOS».

### R09 · Qué canal toca

- **Qué canal toca (8-oct):** `python fab.py canales --actualizar`. Los Shorts NO cuentan para el hueco ni para la pestaña Canales del panel (son extras, 21-oct: `#Shorts` en el título y `"short": true` en `publicados`).

### R10 · Panel de canales al empezar y al terminar

- **Panel de canales al EMPEZAR y al TERMINAR cada video (13-oct):** `python fab.py canales --actualizar` al crear un video (`nuevo`) y al cerrarlo (subido/programado, o abandonado), y di al usuario qué canal se queda antes sin video. Antes, registra la subida en `canales/<alias>.json` → `publicados` (`programado`): el calendario la cuenta aunque la cuota de la API esté agotada. Detalle: `docs/reglas_globales_completas.md` § «PANEL DE CANALES».
- **El panel SIEMPRE al día: cada publicación y cada video que entra a producción (el usuario, 22-nov-2026, al ver «En obra y próximas publicaciones» con Mil por Minuto «atrasado» cuando Takis ya era público):** (1) **Publicar / programar / subir / cambiar miniatura o título:** `yt subir`, `yt publicar` y `yt aplicar` ya releen el canal solos (`refrescar_panel` en `nucleo/youtube.py`); si imprimen «AVISO: el panel no se pudo refrescar», correr `python fab.py canales --actualizar`. Además, registrar en `canales/<alias>.json` → `publicados` con `visibilidad` y la hora REAL (`publicado` = la que da YouTube, nunca una estimada a futuro, o el panel no lo cuenta; `programado` = el ISO del hueco): si la foto de YouTube lo vio privado, el registro gana (`estadisticas.calendario`). (2) **Video nuevo en producción:** `fab.py nuevo` lo pone en el panel solo (sale de `videos/`); en la misma sesión, el `canal:` y el hueco en las primeras viñetas del `ESTADO.md` y el `TITULO` provisional en `guion.py` (si no, la tarjeta dice «Título del video»). (3) **Comprobar:** `curl -s http://127.0.0.1:8765/api/v2/obra` → el canal ya no sale `atrasado` en `libres` y el video nuevo está en `obras`; si no, arreglar antes de dar el paso por cerrado. Vale también para lo archivado o borrado de Studio (sacarlo de `publicados` o marcarlo).

### R11 · Siguiente video con datos

- **Siguiente video con datos (8/11-oct):** antes de proponer tema: `python fab.py ideas <alias>` + `docs/que_funciona.md` → conclusión en `canales/formula/<alias>.md`. Propón 3 temas con video de referencia y ×; repite fórmula cambiando UNA variable; al subir anota `"formato"` en `canales/<alias>.json`.

### R12 · Cierre de video

- **Cierre de video (12-oct):** no está cerrado al subirlo: añade hallazgos y mejoras a `docs/manual_*.md`/`docs/estilo_*.md`, lecciones en `ESTADO.md`; DOI verificados con Crossref.

### R13 · Sin subtítulos quemados

- **Sin subtítulos quemados (30-sep):** texto en pantalla solo para énfasis; el `.srt` se genera aparte.

### R14 · Miniaturas siempre con Flow

- **MINIATURAS SIEMPRE CON FLOW, TODOS LOS CANALES (el usuario, 1-nov-2026):** Claude la genera en Flow (navegador integrado, Nano Banana 2.1, texto dentro, ingredientes reales) con el estilo de cada canal; la de código solo es respaldo provisional y se cambia antes de publicar (`yt aplicar`). **Juegos (el usuario, 6-nov-2026): que PAREZCA EL JUEGO, nunca Pixar/plastilina: fondo real in-game + 1-2 personajes reales + interfaz real (tooltip con estadísticas de un ítem raro, cuadro de misión) + logo. El TEXTO lo escribe Nano Banana en el prompt, nunca PIL (6-nov).** Detalle: `docs/publicacion.md` § «MINIATURAS = FLOW».

### R15 · APIs: cada una con un uso

- **APIs (21-oct): cada una con UN uso.** Imágenes SOLO en **Flow** (navegador); la clave de Google AI Studio es SOLO para Lyria: **nunca imágenes por API**, aunque el modelo aparezca. Sin navegador en la sesión → pedir al usuario que lo active (no buscar vía de pago). ElevenLabs = 3 cuentas en la API (salta sola; 31-oct: 1.ª = 0, 2.ª = 7 815, 3.ª = 2 538). Nunca probar una API de pago «a ver si funciona» ni abrir `canales/tokens/`. Detalle: `docs/apis.md`.

### R16 · Sonido original del juego

- **SONIDO ORIGINAL del juego (el usuario, 26-oct-2026; Warcraft, Tamriel, Runa Caída y Crónicas del gaming):** donde conviene oírlo (música del juego, gritos del personaje, SFX, una canción que se toca) el beat lleva el AUDIO DEL CLIP: `SECUENCIA["ambiente_por"]` (0,5-0,9) → `bajar N --rehacer` lo baja con audio, `armar_musica_ost.py` aparta la OST ahí (−14 dB), `ambiente` + `mezcla`. Narrador encima del clip (demos, tráileres) → Demucs `no_vocals` + Whisper (`videos/oot_remake_cambios/quitar_narrador.py`). Detalle: `docs/estilo_secuencia_yt.md` § «Sonido original».

### R17 · Si la voz nombra un sonido, se oye

- **SI LA VOZ NOMBRA UN SONIDO, SE OYE (el usuario, 31-oct-2026, TODOS los canales):** «escucha la diferencia», «suena a…», una música, voz, grito o canción nombrados = tramo audible de ESE sonido en ese momento, con la voz callada si hace falta (`post` decidido ANTES de `beats`); si no hay audio real, se reescribe la frase. Verbos de oyente: «sí, oíste bien», no «leíste». `chequeo_yt sonidos` avisa solo antes de `voz` y en `chequeo`. Detalle: `docs/estilo_secuencia_yt.md` § «Sonido original» → «Si la voz nombra un sonido». **19-nov-2026: además se COMPRUEBA en el MASTER que se oiga (regla de oro R04 punto 10).**

### R18 · Comentarios de la gente

- **COMENTARIOS de la gente (el usuario, 27-oct-2026; Warcraft, Tamriel, Runa Caída y Crónicas del gaming):** **ANTES DE CADA VIDEO (28-oct) lee los comentarios NUEVOS** con `python fab.py yt comentarios <canal>` (separa NUEVOS desde la última lectura, QUEJAS y SUGERENCIAS, por ♥): **de qué se queja la gente** (lo repetido o con ♥ se corrige EN ESTE video: pronunciación, datos, duración, ritmo, sonido; la voz IA se le reporta al usuario, no se cambia sola) y **las sugerencias con muchos likes** (candidatas a tema → `docs/ideas_guardadas.md`); conclusión en `canales/formula/<alias>.md` y una línea «Comentarios» en el `ESTADO.md` del video. Si el guion lo permite, el video ENSEÑA el comentario real de quien lo pidió o corrigió (`yt comentario <v> <canal> <id>` → pegatina `com_<id>`) y la voz lo menciona. **Agradecimientos (28-oct): cuando el guion lo permita, ≥ 4 capturas repartidas de los mejores comentarios que valoran el trabajo (varios juntos en una escena si un video tiene muchos) y la voz recuerda que todos se leen y se toman en cuenta para mejorar.** **Críticas (el usuario, 11-nov-2026, sustituye al «1 por video» del 30-oct; Warcraft, Tamriel, Runa Caída, Expediente 141 y Crónicas del gaming): MÍNIMO 2-3 por video, repartidas, contestadas con SARCASMO y CONTRABURLA INTELIGENTE («hay que papearlos»): la crítica exagerada o sin razón se contesta EN el video a su nivel, amable por fuera y sarcasmo por debajo, con un remate ingenioso para que la gente se ría y se sienta de nuestro equipo. Se burla del comentario, no de la persona (sin insultos ni nada personal); una queja justa no se contesta así, se corrige.** **SUBE EL TONO (el usuario, 4-dic-2026, TODOS los canales: «las críticas respóndelas con más sarcasmo o ironía, la idea es dejar en ridículo al que critica y que a los demás espectadores les dé gracia, incluso puedes ser ácido si es necesario»): el que critica queda EN RIDÍCULO delante del público, con ironía visible y ácida si hace falta (tomarle la palabra hasta el absurdo, devolverle su propia frase como prueba en su contra, el dato que lo deja sin piso, remate seco y citable), dicho con voz calmada; el blanco es quien lo escribió EN CUANTO AUTOR de ese comentario (su lógica, sus palabras, su ortografía, su seguridad sin pruebas). Siguen los límites de `estilo_secuencia_yt.md` § 2c (nada de físico, origen, familia, groserías ni menores, ni mandar a la gente a contestarle: acoso para YouTube y riesgo de monetización) y la queja justa se corrige sin burla.** **PEDIR NO ES CRITICAR (el usuario, 5-dic-2026, `er_lugares_pisaste`, @johncastillo5031 pidiendo «Te faltan las atrocidades de Sellen» dos veces: «fuiste muy duro en esa respuesta… no nos dio una ofensa tan pesada»): el ácido se gana con la ofensa: quien pide un tema, aunque lo repita, NO es un crítico; recibe una broma amable que termina A SU FAVOR («tu plegaria sí se escuchó») y su pedido se apunta. La dureza va en proporción a lo que escribió (crítica injusta y segura de sí = ácido; queja suave = ironía ligera; pedido o duda = cariño). Si no hay 2-3 críticas reales en los últimos 10 días, se ponen MENOS burlas: nunca se fabrica un crítico de un comentario inocente.** **En pantalla SOLO comentarios recientes, como mucho semana y media (10 días; el usuario, 3-nov-2026: «no pongas comentarios tan antiguos»): agradecimientos y críticas incluidos; `yt comentario` rechaza los más viejos.** **Ninguno se enseña dos veces (5-nov-2026): ni la crítica ya contestada ni el agradecimiento ya mostrado en otro video del canal; `yt comentario` rechaza un id ya usado.** **REGLA DE ORO 26-nov-2026 (§R46): tampoco en la VOZ, ni la misma corrección, ni volver a agradecer a la misma persona; `fab.py yt repetidos <v>` antes de `voz`.** **Forma de los agradecimientos (30-nov-2026, §R50, medido con la retención): con anécdota/remate/respuesta, sin anunciar la pausa, ≤ 25 s con gancho al siguiente punto, nunca tras Overgear; «todos se leen» solo una vez, en el cierre.** Nunca inventar ni retocar el texto. Contestar: borrador → visto bueno del usuario → envío espaciado (API permitida con aprobación; sin enlaces ni copias). Detalle: `docs/estilo_secuencia_yt.md` § «COMENTARIOS».

### R19 · Música de los canales de videojuegos = OST

- **Música de los canales de videojuegos (23-oct): Warcraft, Tamriel, Runa Caída y Crónicas del gaming usan la BANDA SONORA OFICIAL del juego del que hablan** (yt-dlp de canales «- Topic»/compositor, una pista por puesto, armada en `audio/musica.wav`), NUNCA Lyria; ejemplo `videos/er_malenia_atrocidades/` (`audio/ost/`). El resto de canales:

### R20 · Música Lyria, biblioteca, SFX y ElevenLabs escritura normal

- **Música (12-oct; biblioteca 21-oct):** siempre Lyria apegada al guion (`LYRIA` en guion.py), nunca procedural. **Antes de pedir Lyria nueva: la BIBLIOTECA** de lo ya generado (`python fab.py biblioteca sugerir <v>` → `usar <id> <v> <tramo>` → `lyria_tramos.py armar`; SFX: `biblioteca sfx buscar …`); Lyria nueva solo para lo que no cubra; **SFX de videos por código (22-oct): `SFX_ELEVEN` en guion.py (ElevenLabs/biblioteca con variantes, sin repetir lo que el canal ya oyó; `fab.py <v> sfx --seco` avisa de los sintetizados repetidos)**; no repetir música ante el mismo público. Al cerrar un video: `biblioteca catalogar` (y `sfx catalogar`). Doc: `docs/musica_biblioteca.md`. Sin saldo (402) y nada en la biblioteca → avisar (a mano en AI Studio: `lyria_tramos.py manual`, ya no es gratis). **ElevenLabs:** escritura normal (cifras, nombres bien escritos), sin fonética (esa es de Chatterbox y de **Applio**: `FONETICA` en guion.py, 13-oct; `docs/voz.md`). **Confirmado por el usuario el 12-nov-2026 con una prueba A/B de las 4 voces de Tamriel: ganó el texto TAL CUAL; la fonética con ElevenLabs suena peor** (`docs/voz.md` § «DICCIONARIO»).

### R21 · La voz nunca habla en otro idioma

- **LA VOZ NUNCA HABLA EN OTRO IDIOMA (el usuario, 10-nov-2026, TODOS los canales y voces):** en `wow_secretos_primeros_niveles` Applio leyó en inglés «Un brazo de Terminator…» (seg. 30) porque `seleccionar` mide la toma entera e `IDIOMA_LIBRE` la dejó pasar. **`python nucleo/idioma_voz.py <v>`** (oración por oración) tras `seleccionar` y antes de `video` (`chequeo` lo corre solo; un fallo bloquea la entrega); arreglo = FONETICA en español para todo nombre extranjero o reescribir la oración; `IDIOMA_LIBRE` prohibido sin oírla. Detalle: `docs/voz.md` § «REGLA: voz Applio».

### R22 · La voz no cita fuentes

- **LA VOZ NO CITA FUENTES (el usuario, 12-nov-2026, TODOS los canales):** nada de «según UESP», «UESP lo midió», «la wiki dice» (`tes_builds_rotas` lo dijo 12 veces: «se escucha como que no sabemos»); se narra como experiencia propia o el dato a secas; fuentes en la descripción. `chequeo_yt` avisa antes de `voz`. Detalle: `docs/estilo_secuencia_yt.md` § «La voz no cita fuentes».

### R23 · ElevenLabs = corchetes de actuación

- **ElevenLabs = corchetes de actuación (7-oct):** `"[sighs] Esa regla murió. [short pause] En Hong Kong."`, modelo **`eleven_v4_turbo`** (por defecto desde el 26-oct-2026: mismos corchetes, MITAD de créditos; `tts_eleven.modelo()` pasa a turbo los guiones nuevos que digan `eleven_v4`). **Sin susurros ni emoción fuerte de excitado en NINGUNA voz ni canal (el usuario, 2-nov-2026: «no me gustan mucho los susurros»):** nada de `[whispers]`, `[excited]`, `[shouts]`; `tts_eleven.SIEMPRE_FUERA` los quita solo. Detalle: `docs/voz.md` § «Corchetes».

### R24 · Nunca varios videos del mismo canal el mismo día; ciclos y frecuencia

- **Nunca varios videos del mismo canal el mismo día (7-oct):** respetar `horario.separacion_min_horas`; lotes en privado y programados en huecos sucesivos (un video suelto se programa solo en su hueco, 20-oct). Antes de publicar: `python fab.py yt videos <canal>` y BITACORA; `--forzar` solo si lo pide expresamente. Ciclos: la verdad está en `horario.ciclo_dias` de `canales/<alias>.json` (el usuario también los edita desde el panel, pestaña «Canales»; no los pises sin datos). Valores al 13-oct-2026 (ajustados por el usuario): Warcraft 3; Kuriox, Wild Next Door, Cronopapel y Plastitube 4; Crónicas del gaming, Tamriel, Sapiens, LogIA y Bitácora 5; Edsonxn 7 (reactivado el 30-oct); Runa Caída 7. **Frecuencia y hora de CUALQUIER canal las decide y cambia Claude con datos cada vez que analiza el canal para un video (13-oct):** edita `horario` en `canales/<alias>.json` (+ `historial`, BITACORA) y se lo dice al usuario; detalle y límites en `docs/publicacion.md` § «Frecuencia y hora».

### R25 · Primero la tele

- **PRIMERO LA TELE (el usuario, 4-nov-2026, TODOS los canales y todo lo de la fábrica):** toda decisión y todo aviso va al **Google TV** si está disponible (prendida y con pantalla encendida): decisiones con `python fab.py tele preguntar "¿…?" --opciones "A|B|C" --esperar 900` en segundo plano (decide con el control y la respuesta te llega; con video adjunto solo si él pidió verlo), tablero con `tele tablero`, avisos con `fab.py avisar` (ya va a la tele primero). **Si la tele no está, la voz de la PC como antes**: los comandos lo hacen solos (`tele` sale con código 4 tras avisar por voz; entonces usa el panel/chat para lo que había que ver). **VIDEOS A LA TELE SOLO SI LOS PIDE (el usuario, 17-nov-2026, TODOS los videos, «para ahorrar tiempo»; sustituye la del 5-nov de mandar todo render solo):** ni avances, ni montajes, ni el MASTER se mandan a la tele por iniciativa propia; solo cuando él diga «mándalo a la tele». Avisos (`fab.py avisar`) y decisiones sin video siguen yendo a la tele. Detalle: `docs/tele.md` § «Regla».

### R26 · Avisar al renderizar

- **Avisar al renderizar (el usuario, 24-oct-2026, TODOS los canales):** en cuanto el MASTER esté (`final` + `verificar` + chequeos automáticos baratos), AVISA al usuario (`fab.py avisar` + mensaje) para que lo vea y decida si está bien o qué revisar; nada de rondas largas de rigor ni re-renders por detalles menores antes de su visto bueno («no perder tanto tiempo en ser tan perfectos»). Lo de abajo sigue valiendo como guía al producir, no como ronda previa obligatoria.

### R27 · Rigor con calidad y detalle

- **Rigor con calidad y detalle (30-sep):** un video no está terminado porque renderizó: revisa a tamaño completo un cuadro cada ~3 s y uno por fase (antes del render largo y sobre el MASTER, hoja 2×3). Bloquean la entrega: escenario vacío, mismo fondo en escenas distintas, mapa sin geografía real, figuras mal hechas/flotando, texto que choca o se sale, cuadros negros, algo quieto > 2 s, personajes diminutos. Densidad mínima: ≥ 3 planos de profundidad, detalle propio del lugar, animación ambiente continua. Kurzgesagt = MUY buena calidad (no vector plano). Lista de errores: `docs/estilo_kurzgesagt.md` § «ERRORES A NO REPETIR». Si el usuario critica calidad, arregla también el estilo (kit + doc) y apunta la lección. Entre tardar más y entregar flojo: lo primero. Al crear/mejorar un estilo/kit actualiza en la misma sesión `docs/estilo_*.md`, esta tabla, `docs/api_kz.md` (`python nucleo/api_kz.py`) y `nucleo/datos/galeria.json`.

### R28 · No reciclar escenas entre videos

- **No reciclar escenas entre videos:** escenas y utilería propias; solo primitivas del kit.

### R29 · Campaña de suscripción

- **CAMPAÑA DE SUSCRIPCIÓN (el usuario, 30-oct-2026; Runa Caída y Tamriel, todo video nuevo):** tramo de 6-10 s hacia el 70-80 % (antes del último puesto), con la cifra real («de cada cien que ven esto, solo N están suscritos», línea `suscritos` de `yt metricas`) y la meta (Runa 500 → 1 000, Tamriel 7 000 → 10 000), MG de interfaz del juego, y una frase en el cierre. El enlace en la descripción lo pone `yt subir` solo (`campana_subs`). Medir a 7 días. Detalle: `docs/estilo_secuencia_yt.md` § «CAMPAÑA DE SUSCRIPCIÓN».

### R30 · Mapas con ruta y SFX del juego

- **Mapas con ruta y SFX del juego (el usuario, 29-oct-2026; Warcraft, Tamriel, Runa Caída y Crónicas del gaming):** siempre que el guion lo permita, mapa real con ruta (dónde inicia y sus objetivos); en listas de misiones, **al menos la mitad de los puestos** (coordenadas reales de UESP: `videos/tes_misiones_imperdibles/_coords_uesp.py`). Los SFX del video salen del **mismo juego** (sonidos de interfaz y de mundo), no de ElevenLabs, salvo que el juego no lo tenga. Detalle: `docs/estilo_secuencia_yt.md` § «MAPAS REALES CON RUTA» y § «SONIDO ORIGINAL».

### R31 · Fotos en el mapa

- **Fotos en el mapa (23-oct, TODOS los canales):** en toda escena de mapa, cuando la voz nombra un personaje, lugar u objeto (p. ej. los ítems que hay que juntar), sale su FOTO REAL junto a su marcador y se va al pasar al siguiente (`mg_mapa`/`mg_wow.ruta`: 5.º elemento del punto; nunca imagen inventada). Detalle: `docs/reglas_globales_completas.md` § «RIGOR».

### R32 · Cada imagen es de lo que se nombra (identidad)

- **CADA IMAGEN ES DE LO QUE SE NOMBRA, COMPROBADO POR IDENTIDAD, NO POR NOMBRE (el usuario, 6-nov-2026, TODOS los canales):** en `bt_jefes_ranking` la voz decía «Moggies» (los guerreros tigre de Targitzan) y salió Moggy, el osito hijo de Boggy: mismo nombre, otro personaje (ya había pasado en otro video). Toda pegatina, foto, ficha con icono o foto de mapa se comprueba contra su FUENTE (infobox de la wiki: especie, mundo, juego, página «(Enemy)»/desambiguación) y en la hoja `previews/pegatinas_check.jpg` (cada imagen con la frase de la voz que la llama), mirada a mano antes del render. Homónimos, versiones de otro juego y personajes parecidos = rehacer la descarga. Detalle: `docs/reglas_globales_completas.md` § «CADA IMAGEN ES DE LO QUE SE NOMBRA».

### R33 · Promesas visuales comprobadas antes del render

- **PROMESAS VISUALES COMPROBADAS ANTES DEL RENDER (el usuario, 5-nov-2026, TODOS los canales y motores):** toda frase que describe algo que el espectador debería ver se apunta en `promesas.md` (frase, segundo, cómo se ve) y se comprueba con un cuadro real en `previews/promesas_NN.jpg`; lo que no se ve se arregla (clip, dibujo, pegatina, Flow) o la frase se reescribe antes de la voz. Ejemplo del fallo: `bt_50_secretos` puesto 2. Detalle: `docs/reglas_globales_completas.md` § «PROMESAS VISUALES».

### R34 · Todo lo que se nombra se muestra

- **TODO LO QUE SE NOMBRA SE MUESTRA, CON VIDEO DE PREFERENCIA (el usuario, 10-nov-2026, TODOS los canales; OBLIGATORIO en secretos y huevos de pascua):** objeto, personaje (el que habla, con su cara), lugar o paso del secreto = clip que lo enseña en ese segundo; si no hay, captura nítida a pantalla completa (`pant()`) o pegatina GRANDE; el mapa solo dice dónde, no basta. Pegatina borrosa = no cuenta. La voz habla como quien estuvo ahí, nunca «revisé los videos». Fallo: `wow_secretos_primeros_niveles` (brazo de Terminator, caja de pesca de Loch Modan, Ruinas de Lordaeron). Detalle: `docs/estilo_secuencia_yt.md` § «TODO LO QUE SE NOMBRA SE MUESTRA».
- **EFECTOS FUNCIONANDO (el usuario, 19-nov-2026, TODOS los canales; regla de oro):** cuando la voz nombra un hechizo, encantamiento, poder, efecto de una armadura o arma, o una escena, se ve **funcionando** en ese segundo, no solo el objeto quieto. Orden: (1) clip donde se vea el efecto activo (búsqueda «<objeto> effect / in action / showcase»); (2) si no hay clip, foto o captura real del efecto activo (`pant()` o pegatina GRANDE); (3) último recurso, Flow con los gráficos del juego, como captura real, marcado RECREACIÓN (R35/R36). Se suma a lo que ya hay. Fallo: `tes_armaduras_poderosas` p20, el Semblante de Mzund sin el chorro de vapor. Va en `promesas.md`/`escenas.md`.

### R35 · Las escenas importantes se ven en movimiento

- **LAS ESCENAS IMPORTANTES SE VEN EN MOVIMIENTO (el usuario, 18-nov-2026, TODOS los canales):** cuando la voz cuenta un suceso que vale la pena ver (una muerte, una descarga, una traición, el remate de un experimento; en `fo_refugios_25` la bicicleta del 88 que electrocuta salió con pegatina y otro clip), se busca el CLIP REAL de ese momento (subtítulos automáticos de las guías + grep, otra guía, en inglés) y va en ese segundo; **último recurso: video de Flow de 4-6 s en 360p con descarga «720p mejorada»**, con ingredientes reales y marcado RECREACIÓN. Solo donde de verdad haga falta, no en todo el video. Lista `escenas.md` + hoja de cuadros antes de entregar. Detalle: `docs/estilo_secuencia_yt.md` § «LAS ESCENAS IMPORTANTES SE VEN».

### R36 · Lo que no existe se genera en Flow como captura real

- **LO QUE NO EXISTE O NO SE ENCUENTRA, SE GENERA EN FLOW COMO CAPTURA REAL (el usuario, 5-nov-2026, TODOS los canales):** si la voz nombra algo que se debería ver y no hay imagen ni clip en internet/YouTube (contenido cortado o beta, personajes o escenarios sin arte, documentos de diseño, versiones nunca terminadas), Claude lo genera en **Flow** (navegador integrado, Nano Banana 2.1) con **ingredientes reales del juego/tema** (capturas, renders, el escenario más cercano) para que salga como **foto real del juego, con su estilo gráfico** (N64 = polígonos y texturas de N64, no ilustración). Lo cortado/beta va con aspecto de beta (rótulo «BETA / RECREACIÓN» chico en la ficha, nunca presentado como captura auténtica). Ejemplos: el Jinjo musculoso y la torre de la bruja nunca terminada de `bt_50_secretos`. Va como `pant()` o pegatina en el momento en que la voz lo nombra. **Ampliada (5-nov): también pegatinas, mapas, fondos o lo que sea, cuando no se encuentre material O para ENRIQUECER el video** (siempre con ingredientes reales y su estilo; un mapa de Flow sigue la geografía real conocida y va marcado como ilustración). Detalle: `docs/estilo_secuencia_yt.md` § «REGLA DE ORO» (fila «Lo que no existe»).

### R37 · Estilo por canal fijo

- **Estilo por canal fijo (30-sep):** `ESTILO_VISUAL` debe coincidir con el motor usado; no cambiar de motor por comodidad, preguntar.

### Cabecera de la tabla de estilos

| Canal (alias) | Estilo | Copiar de | Doc |
|---|---|---|---|

### C01 · Canal Bitácora Perdida

| Canal (alias) | Estilo | Copiar de | Doc |
|---|---|---|---|
| Bitácora Perdida (`bitacora_perdida`) | Kurzgesagt ISOMÉTRICO + mapas con relieve real + retratos REALES en marco (`nucleo/kz_retrato_real.py`) · **segunda línea (4-nov-2026): DOCUMENTAL DE PERSONAJE ANTIGUO** (antes de Cristo; calco de Detrás del Enigma + Homo Narrans: cine oscuro de Flow + grafismos sobre negro + artefactos reales sobre piedra; kit `nucleo/docu_antiguo.py`; **regla: cada escena con animación propia, `A.firma` única**) | `videos/independencia_mx/` · antiguo: `videos/ramses_ii/` | `docs/estilo_kurzgesagt.md` §A (leer entera) · `docs/estilo_docu_antiguo.md` |

### C02 · Canal Neon Swamp Files (antes Cronopapel)

**27-dic-2026 (el usuario: «hagamos video nuevo… lista interesante de GTA 6 usando el estilo de warcraft… canal en ingles pero también tendrá voz en español» y «ve convirtiendo el canal de cronopapel a este nuevo con su logo nuevo, nombre, etc todo y configuralo para varios idiomas»; «los videos viejos ponlos en privado yo los borraré»):** mismo canal UCqwn92RiGu4DbSlRSijj4ew, @NeonSwampFiles, alias `neon_swamp_files`, arte en `canales/arte/neon_swamp_files/`, plan en `canales/formula/neon_swamp_files.md`. Lo que sigue es la ficha de Cronopapel, retirado; su estilo queda disponible en el catálogo.

| Canal (alias) | Estilo | Copiar de | Doc |
|---|---|---|---|
| Cronopapel (`cronopapel`) | Boceto + guache, mapa con relieve ETOPO1; MUCHOS elementos (un dibujo por frase, nada de mapa solo > 1,5 s). **Voz ElevenLabs «Alberto Rodríguez» `l1zE9xgNpUTaQCZzpNJa` desde el 22-oct-2026** (antes Dan). **Desde el 22-oct-2026 los dibujos son PEGATINAS DE FLOW con los dibujos del kit como ingrediente (el usuario: «haz así los próximos»)**. **Desde el 22-oct-2026: link de Google Maps de cada lugar en la descripción, decirlo en el video y ≥ 3 fotos reales/min.** **Mapa con UBICACIÓN (22-oct-2026, elegido por el usuario): apertura con México entero → zoom al estado con fronteras a lápiz, vecinos, minimapa y cartela; mapa de región con estados cuando cruza varios (`UBICACION` en guion.py + `R.ubic`, `nucleo/crono_ubicacion.py`).** Short vertical: `primer_foton/` | `videos/historia_jalisco/` (mapa: `historia_egipto/`) | `docs/estilo_boceto_guache_mapa.md` § «Dibujos en Flow» |

### C03 · Canal Nadie Lee la Misión (antes Sapiens con Wifi)

**21-dic-2026 (el usuario: «vamos a hacer historias de misiones famosas y no tan famosas del WoW, misiones reales… como viendo un capítulo de cualquier serie actual… no va a ser un documental… cada personaje tiene su voz, hay personalidades»; «capítulos de 22 a 25 minutos… aislados, así como lo hace Black Mirror»; «hay que cambiarle todo… tú escoges el nombre, el estilo visual, el banner, todo»):**
| Canal (alias) | Estilo | Copiar de | Doc |
|---|---|---|---|
| **Nadie Lee la Misión** (`nadie_lee_la_mision`, @NadieLeeLaMision, UCkXoSaafirz7BvxD914kXkA; arte en `canales/arte/nadie_lee_la_mision/`) | Serie de ficción en español: misiones REALES actuadas en 3D (`capas_novela.js`, `novela.py`); noche azul, luz de vela y oro; signo de exclamación-vela | `videos/_kit_atlas3d/ajolote/2026-12-21_novela_lore/` | `canales/formula/nadie_lee_la_mision.md` · `docs/formato_novela_ia.md` |
- Lanzamiento (el usuario): primeros actos de prueba → episodio 1 completo → tráiler con sus escenas → anuncio en un video de Crónicas de Warcraft con buenas vistas.
- Los 6 videos de Sapiens quedaron PRIVADOS (no borrados); su config en `canales/respaldos/sapiens_con_wifi_hasta_2026-12-21.json`.

**Antes (hasta el 21-dic-2026), Sapiens con Wifi:**

| Canal (alias) | Estilo | Copiar de | Doc |
|---|---|---|---|
| Sapiens con Wifi (`sapiens_con_wifi`) | Doodle (`doodle`, `doodle_psicodelico`, `recortes`) | `neandertales/`, `un_dia_30mil/` | `docs/flujo_produccion.md` |

### C04 · Canal Kuriox

| Canal (alias) | Estilo | Copiar de | Doc |
|---|---|---|---|
| Kuriox (`kuriox`) | **DESDE EL 14-dic-2026: ACUARELA PINTADA A MANO (la del cachalote) CON LA VARA DE CALIDAD §R75** (`docs/estilo_kuriox_caricatura.md`: manos bien construidas, 12 principios, efectos en capas, tira de movimiento; los kits planos `mg_estuche`/`mg_cocina` quedan retirados como acabado; prueba `chile_dentro/`) · antes: Kurzgesagt con mascota **Kuri**; Shorts verticales; muy dinámico · variante **acuarela pintada a mano por código** (4-nov-2026: papel, lavados con borde húmedo, tinta que hierve a 12 fps, chibi, SFX sintetizados) | `sol_apagado_8min/`, `historia_60/` · acuarela: `ballena_estomago/` | `docs/estilo_kurzgesagt.md` · `docs/estilo_acuarela_pincel.md` |

### C05 · Canal Edsonxn

| Canal (alias) | Estilo | Copiar de | Doc |
|---|---|---|---|
| Edsonxn (`edsonxn`, reactivado el 30-oct-2026: Claude lo lleva, el usuario supervisa; primeros 5 videos con su visto bueno expreso antes de subir) | **Jefe de Robots**: la IA (Token, voz ElevenLabs) narra lo que se crea con IA y la trayectoria de Edson desde 2017 sobre GRABACIONES REALES de la fábrica con cámara (`nucleo/robotaller.py`, `nucleo/montaje_real.py`); El Jefe = foto recortada con su voz clonada (`nucleo/jefe_canadiense.py`). **Protegidos, ni nombre ni imagen: Warcraft, Tamriel y Runa Caída; nunca dinero, claves, correo ni dirección remota.** `python nucleo/filtro_canal.py <v>` antes de la voz y antes de subir; `"contenido_sintetico": true` en youtube.json · variante vertical **Disección en vivo** (5-nov-2026: grabación real en un monitor abierta con rayos X + la misma física simulada en Python en plano tipo Kurzgesagt; kit `nucleo/diseccion.py`) | `videos/robotaller_mes1/` · disección: `euphoria_robots/` | `docs/estilo_jefe_robots.md` (rutina semanal incluida) · `docs/estilo_diseccion.md` |

### C06 · Canal LogIA

| Canal (alias) | Estilo | Copiar de | Doc |
|---|---|---|---|
| LogIA (`logia`) | Noir B/N, medios REALES en B/N de tinta (foto real de cada persona pública, yt-dlp ≤ 8 s con crédito), voz ElevenLabs con corchetes. **Desde el 21-oct-2026 también noir con PEGATINA FLOW** (Flow pinta fondos/hojas en tinta y aguada, el código anima; mucho mejor que el kit dibujado por código) | `informante_2027/`, `ia_noir/` · pegatina: `secreto_ia/` | `docs/estilo_noir.md` · `docs/estilo_pegatina_flow.md` §7a |

### C07 · Canal Full Loot Stories (antes Plastitube)

**25-dic-2026 (el usuario: «quiero hacer un canal de Albion Online nuevo… en inglés usando el Kit Atlas»; con la captura de Plastitube: «este canal hay que transformarlo en ese nuevo, configúralo completo»):**

| Canal (alias) | Estilo | Copiar de | Doc |
|---|---|---|---|
| **Full Loot Stories** (`full_loot_stories`, @FullLootStories, mismo canal UCVyWl1OmMqJ1PyOM0m-mjHw; arte en `canales/arte/full_loot_stories/`) | Documentales en INGLÉS de robos, traiciones, guerras y caídas de imperios de JUGADORES en Albion Online, sobre el mapa 3D con piezas REALES del juego («debes usar objetos reales de Albion… eso parece una caricatura random») + clips; voz Zane; música propia; doblaje automático encendido | `videos/_atlas_albion/` | `canales/formula/full_loot_stories.md` · `docs/estilo_atlas3d.md` |
- Los 22 videos de Plastitube quedaron PRIVADOS (no borrados); respaldo de config, lista, logo y banner en `canales/respaldos/plastitube_*`.
- Candados: dato con fuente o dicho como afirmación; «DRAMATIZED» en lo recreado; no acusar a personas reales; modelos extraídos fuera de git (riesgo de la EULA, ya hablado con el usuario).

**Antes (hasta el 24-dic-2026), Canal Plastitube:**

| Canal (alias) | Estilo | Copiar de | Doc |
|---|---|---|---|
| Plastitube (`pieza_oculta`) | Secuencia Flow plastilina (motor `secuencia`, no se dibuja por código), voz Dan | `bichos_invierno/`, `aranas_otono/`, `teflon_sarten/` | `docs/estilo_secuencia_flow.md` |

### C08 · Canal Wild Next Door

| Canal (alias) | Estilo | Copiar de | Doc |
|---|---|---|---|
| Wild Next Door (`wild_next_door`) | **EN INGLÉS.** Secuencia Flow dibujo animado, Chatterbox EnglishComic, Lyria; «Never Kill a X»; **foto REAL de cada animal como pegatina animada ~4-5 s al presentarlo (18-oct)** | `videos/arana_techo/` | **`docs/manual_wild_next_door.md` (leer primero)** |

### C09 · Canal Crónicas del gaming

| Canal (alias) | Estilo | Copiar de | Doc |
|---|---|---|---|
| Crónicas del gaming (`cronicas_gaming`) | **Nintendo/retro** (VUELVE el 19-oct-2026; el terror CRT queda como especial): SECUENCIA YT como Warcraft/Tamriel/Runa (gameplay por beat con `url`+`desde`, serie Ninbanyan NSO), pegatinas reales, fichas TRANSLÚCIDAS con la interfaz de CADA juego (kit por juego: `nucleo/mg_majora.py` = diálogo N64 + cartel «Amanecer…», 23-oct); mapas reales con ruta con un tema de `mg_mapa` adaptado a CADA juego (23-oct); OST oficial del juego; voz ElevenLabs **Carlos Aguilar `8MeTTgXVwMEhRVfblXOj` (grave) desde el 12-nov-2026, elegida por el usuario; el 1.er video lleva votación contra un pedacito de Hope, la voz anterior** (`canales/formula/cronicas_gaming.md` § 12-nov); miniatura Flow con ingredientes reales | `videos/majora_mask/` (antes `zelda_oot/`, `banjo_tooie/`) | `docs/estilo_secuencia_yt.md` § Crónicas del gaming (terror CRT: `docs/estilo_terror_crt.md`) |

### C10 · Canal Crónicas de Warcraft

| Canal (alias) | Estilo | Copiar de | Doc |
|---|---|---|---|
| **Crónicas de Warcraft** (`cronicas_warcraft`) — **CANAL N.º 1** | Motor **SECUENCIA YT** (`nuevo <v> --yt`): clip de gameplay yt-dlp por beat + apoyos + 3 motion graphics + **PEGATINAS siempre** (imagen real de cada personaje/objeto nombrado, 18-oct) + **MG NUEVOS propuestos para cada guion** (diagramas propios: relaciones, fusiones, series; 19-oct, también Tamriel y Runa) + **MAPAS REALES del juego con ruta animada** en misiones y «¿dónde está?» (23-oct, también Runa, Tamriel y Gaming, cada uno con su tema: `nucleo/mg_mapa.py`, helper `mapa()` de la plantilla); voz **Johnny de ElevenLabs** desde el 2-nov-2026 (corchetes SIN `[whispers]` ni `[excited]`; el 1.er video abre con la discusión a 3 voces (Applio, Remy Eleven, Johnny) y alterna Remy Eleven ↔ Johnny ≥ 2 veces; `docs/voz.md`; antes Applio Remy + RVC); patrocinio Overgear (CRONICAS10, **código dicho con nuestra voz, del creativo solo la imagen**); `FONETICA` solo para lo que se oiga mal (con Applio: todo nombre inglés); `final` anexa la pantalla final del canal. **Mudándose desde `C:\googleimagenes` (13-oct-2026)**; Runa Caída (`runa_caida`) después, con Chatterbox | `D:\videosnuevos\cronicas_de_warcraft\tauren_carrera_prohibida\` (sistema viejo) | **`docs/migracion_googleimagenes.md` (leer primero)** · `docs/estilo_secuencia_yt.md` |

### C11 · Canal Runa Caída

| Canal (alias) | Estilo | Copiar de | Doc |
|---|---|---|---|
| Runa Caída (`runa_caida`) | SECUENCIA YT de Elden Ring, «Las 5 … QUE IGNORASTE» de ~6-7 min, voz **«el Profeta» de ElevenLabs `HNSF1CTQmub252yhXROX` PLANA desde el 11-nov-2026** (sin risas ni alegría; a veces `[annoyed]`/`[growls]`; antes Chatterbox `Faraon` + `FONETICA`; votación en comentarios «narrador anterior / nuevo profeta»), MG de interfaz de Elden Ring por código (`nucleo/mg_er.py`: fichas de descripción con icono real) + mapas con ruta (tema `er`), sin patrocinio; miniatura = la del ganador de Márika cambiando el personaje | `videos/er_radagon_atrocidades/` | `docs/estilo_secuencia_yt.md` § «Runa Caída» |

### C12 · Canal Crónicas de Tamriel

| Canal (alias) | Estilo | Copiar de | Doc |
|---|---|---|---|
| Crónicas de Tamriel (`cronicas_tamriel`) | Misma fórmula que Warcraft (SECUENCIA YT, listas de 8, gema) con voz **el Profeta de ElevenLabs** `HNSF1CTQmub252yhXROX` desde el 12-nov-2026 (GANÓ la votación: narra 8 de cada 10 datos y se burla desde arriba; Johnny, MariCarmen y Hope se PELEAN entre ellos por los otros 2; ej. `videos/tes_builds_rotas/`; antes Johnny, 2-nov), MG de interfaz de Skyrim por código (`nucleo/mg_tes.py`) + mapas con ruta (tema `tes`), sin patrocinio; **miniatura con el estilo PROPIO del canal** (pergamino + píldoras), no la de Warcraft | `videos/tes_misiones_daedricas/` | `docs/estilo_secuencia_yt.md` § «Crónicas de Tamriel» |

### C13 · Canal Gaia Eterna

| Canal (alias) | Estilo | Copiar de | Doc |
|---|---|---|---|
| Gaia Eterna (`gaia_eterna`, @EternaGaia-MX, canal de la esposa del usuario; alta 29-oct-2026) | **Historias contadas de lore de WoW** (el formato de «Pamela»): pegatina Flow + pegatinas reales + **mapas reales con ruta** + **SFX del juego**; narradora = **su voz clonada** ElevenLabs `BwV6RplmLHPGm7QVf6II` (cuenta 2) = `rSJsPLy2zPAYOmKjmoor` (cuenta 4; misma grabación, 29-dic-2026) + **voces de personajes** ElevenLabs con corchetes (`VOZ_POR_FRASE`); 40+ min; Lyria | `videos/wow_darrowshire/` · 1.º: `videos/gaia_crematoria/` | `docs/estilo_pegatina_flow.md` § 8 |

### C14 · Canal Snap Theory (antes Cuerpo en Neón)

**20-dic-2026 (el usuario: «convertir el de Cuerpo en Neón… borrarlo todo, nueva identidad, en inglés, canal de la NFL de análisis de jugada… el Atlas lo vamos a aprovechar en los análisis de jugada»):**
| Canal (alias) | Estilo | Copiar de | Doc |
|---|---|---|---|
| **Snap Theory** (`snap_theory`, @SnapTheory3D, mismo canal UCAn3gnOyX2Ec0BhO99o0wGA; arte en `canales/arte/snap_theory/`) | NFL en INGLÉS: análisis de jugadas RECREADAS en 3D con el Kit Atlas (campo nocturno detallado, jugadores con número y posición, formaciones, flechas de rutas, la lectura de la defensa, cámara que congela y gira, partículas y SFX), noticias ≤ 3 días (§R49) y tendencias; identidad holograma cian (O = ofensiva) + naranja (X = defensa), lema «Every play, rebuilt in 3D»; voz ElevenLabs en inglés; doblaje automático ENCENDIDO | — | `canales/formula/snap_theory.md` · `docs/estilo_atlas3d.md` |
- **Candados propios:** (1) CERO metraje de partidos/transmisiones de la NFL ni de sus canales: la NFL reclama con Content ID y un video reclamado NO se dobla (lección de Mapped in Blocks, §C22); excepción a §R71/§R69 (clips reales) y a la regla de «clips reales» del Kit Atlas: aquí la jugada recreada ES el clip. (2) Sin el escudo de la NFL ni logos de equipos en arte, miniaturas ni pantalla (marcas registradas); colores de equipo y nombres reales de jugadores/equipos sí, como comentario. (3) Descripción con aviso de canal independiente no afiliado. (4) Música propia sin reclamos.
- Los 11 videos de Cuerpo en Neón quedaron PRIVADOS (no borrados); su config en `canales/respaldos/cuerpo_en_neon_hasta_2026-12-20.json`.

**Antes (17-oct a 19-dic-2026):**

| Canal (alias) | Estilo | Copiar de | Doc |
|---|---|---|---|
| Cuerpo en Neón (`cuerpo_en_neon`, @cuerpoenneon; antes «Cuentas Pendientes», reconvertido el 17-oct-2026) | **Línea blanca + neón**: secuencia Flow con efectos (FX `neon`), palabras clave gigantes; emociones y fisiología explicadas; voz ElevenLabs Alejandro Durán + Lyria | `videos/freno_enojo/` | `docs/estilo_linea_neon.md` |

### C15 · Canal Expediente 141

| Canal (alias) | Estilo | Copiar de | Doc |
|---|---|---|---|
| **Expediente 141** (`cronicas_cod`, @Expediente141, alta 2-nov-2026; arte en `canales/arte/expediente141/`) — **objetivo: patrocinio Overgear** | Fórmula de Warcraft/Tamriel en CoD (SECUENCIA YT, OST oficial, sonido original, pegatinas, MG, mapas): secretos/lo eliminado, personajes y villanos explicados, largos «para dormir»; Shorts de MW4. Voz **Damián de ElevenLabs** `BPwS5yO6aXvwg8auqNwS` (tono de sargento, 2-nov) | `videos/tes_secretos_40/` (regla de oro) | `canales/formula/cronicas_cod.md` · `docs/estilo_secuencia_yt.md` |

### C16 · Canal Crónicas de League of Legends

| Canal (alias) | Estilo | Copiar de | Doc |
|---|---|---|---|
| **Crónicas de League of Legends** («Crónicas de ligoleyen», UCXU8DV4QJ24yhwXmrR_eLhw; sin `canales/<alias>.json`, subida por Studio en el navegador) | **ANÁLISIS TÁCTICO** de esports: VOD de LoL Esports con pausas, rebobinado y cámara lenta + telestrador (`nucleo/mg_tactica.py`) + gráficos de transmisión (`nucleo/mg_lol.py`) + jugada clave en 3D y capas 3D sobre el VOD (`nucleo/tactica3d`); voz ElevenLabs JC; tramos en vivo con la narración original; sin spoiler. Skill `cronicas-lol` | `videos/lol_semana2/` (resumen semanal) · `videos/lol_worlds_2026/` (3D) | `docs/estilo_analisis_tactico.md` § «GUÍA RÁPIDA» |

### C17 · Canal T Menos Cero

| Canal (alias) | Estilo | Copiar de | Doc |
|---|---|---|---|
| **T Menos Cero** (`t_menos_cero`, @TMenosCero, UCJWoU8OmjIHlKZjKECRc5YQ, alta 14-nov-2026 bajo la cuenta de Edsonxn; arte en `canales/arte/t_menos_cero/`) | **Cohetes y exploración espacial en 3D**: kit **LÍNEA 3D** (alambre blanco sobre negro, transmisión de lanzamiento, HUD con reloj T+ y tiempos oficiales; `nucleo/linea3d.py` + `linea3d_cohetes.py` + `linea3d_starship.py`) alternado con video real de la misión (yt-dlp) con capas encima y diagramas; largos de ~12 min; voz ElevenLabs Alberto Rodríguez | `videos/cohete_crs30/` (prueba de 1 min) | `docs/estilo_linea3d.md` · `canales/formula/t_menos_cero.md` |

### C18 · Canal Radio Yermo

| Canal (alias) | Estilo | Copiar de | Doc |
|---|---|---|---|
| **Radio Yermo** (`radio_yermo`, @RadioYermo, UClZr07HzwBSQbMgOvdSej_w, alta 17-nov-2026 bajo la cuenta de Edsonxn; arte en `canales/arte/radio_yermo/`) | **Fallout con la MISMA receta que Tamriel** (SECUENCIA YT, listas, pegatinas, MG, mapas con ruta tema `fo`, OST y sonido original, comentarios); narrador «el Locutor» de una radio del Yermo = **el Profeta de ElevenLabs `HNSF1CTQmub252yhXROX` con el filtro de radio en modo B** (saludo y remates por la radio, datos con el narrador cerca; `nucleo/fx_radio.py`; elegido por el usuario el 17-nov-2026); kit Pip-Boy `nucleo/mg_fo.py` pendiente del 1.er video. **Tamriel lo recomienda en cada video nuevo, AL FINAL (cierre + pantalla final «Canal»; nunca a la mitad; desde que tenga ≥ 2 videos públicos; 18-nov)** (§ CANAL HERMANO; `promo_canal` en la descripción) | `videos/tes_secretos_40/` (regla de oro) | `canales/formula/radio_yermo.md` · `docs/estilo_secuencia_yt.md` § «Radio Yermo» |

### C19 · Canal Amaya Vibes

| Canal (alias) | Estilo | Copiar de | Doc |
|---|---|---|---|
| **Amaya Vibes** (`canal_amaya`, canal de Amaya, la hija del usuario, 12 años; alta 10-nov-2026; el YouTube lo crea el usuario: no subir sin su OK) | **SCRAPBOOK COQUETTE** (listas para preadolescentes: «15 sí y 10 NO»): vichy/rayas pastel, letras recortadas pastel, stickers de productos de Flow + dibujados por código, SU AVATAR de presentadora, sellos ¡SÍ PÍDELO!/NI SE TE OCURRA, etiquetas $; voz ElevenLabs Regina (narra Amaya: «Soy Amaya»); Lyria coquette; SFX por código; sin memes dudosos | `videos/amaya_navidad/` | `docs/estilo_scrapbook_coquette.md` |

### C20 · Canal Mil por Minuto

| Canal (alias) | Estilo | Copiar de | Doc |
|---|---|---|---|
| **Mil por Minuto** (`mil_por_minuto`, @MilPorMinutoMX, UCszgmM9dLbLQBl0kfLIM-Ag, alta 19-nov-2026 bajo la cuenta de Edsonxn; arte por código en `canales/arte/mil_por_minuto/`; el usuario solo verifica) | **Cómo se fabrican las marcas conocidas + el NEGOCIO** (público general; ref. JPaniagua Docs, Maruchan ×19,7): SECUENCIA YT con clip real por beat (planta y anuncios oficiales) + firma propia: **CONTADOR de producción** en una esquina, **PLANO animado de la línea** estación por estación (`nucleo/mg_planta.py`, pendiente del 1.er video, de fotos reales de las máquinas), cifras gigantes, mapa con ruta planta → tiendas (tema `planta` de `mg_mapa`/`peg_estilos`), Flow «RECREACIÓN» para el interior de máquinas; 15-18 min con suscripción ~4:30 y trivia ~9:00; voz ElevenLabs **Brian C** `Czw3Dn181ypdrCOnPfif` sin filtro; Lyria (no es canal de juegos) + SFX de máquinas; protegido en `filtro_canal.py` (prefijo `mpm_`); horario provisional cada 4 días 18:37 CDMX | `videos/tes_secretos_40/` (regla de oro) | `canales/formula/mil_por_minuto.md` · `docs/estilo_secuencia_yt.md` |

### C21 · Proyecto Campaña Daniel Cervantes (no es canal de YouTube)

| Proyecto (alias) | Estilo | Copiar de | Doc |
|---|---|---|---|
| **Campaña Daniel Cervantes** (27-nov-2026; `videos/campana_dc_<tema>/`; sin canal, sin `yt subir`, sin panel de publicación; el usuario y un amigo quieren llevar la campaña digital de Daniel Cervantes, PAN, Juchipila) | Demos VERTICALES 1080×1920 de ~90 s, una propuesta por video (agua, basura, alumbrado, salud): maqueta de **arcilla 3D** del valle real (Copernicus + OSM) con plan JSON + escenas de estudio transparentes, cortinilla azul/cian, foto de Daniel en duotono, tarjetas de propuesta; cada dato con fuente oficial en `guion.md`. **Voz clonada de Daniel con su permiso** (cuenta 4 `U6S3DHgp2HdE70osCRov`, `eleven_v4_turbo`, sin corchetes, estabilidad .65) narrando en PRIMERA PERSONA. Prohibido: seguridad y «a dónde va tu dinero»/nóminas. `voz_clon/original.ogg` = conversación privada (en `.gitignore`, nunca transcribir ni compartir). Nada se publica sin OK; entrega por Rayo | `videos/campana_dc_agua/` | `docs/campana_daniel_cervantes.md` |

### R38 · Reels de Facebook «Que pasa en Juchipila»

Reels de Facebook «Que pasa en Juchipila»: secuencia con efectos VERTICAL (`jch_<tema>`), receta en `C:\PaginaFace\CLAUDE.md` § «hazme un reel»; no van a YouTube.

### R39 · Video sin canal: preguntar antes + catálogo de otros estilos

**VIDEO SIN CANAL: preguntar antes** (AskUserQuestion): (1) secuencia con efectos tipo Flow (`docs/estilo_secuencia_fx.md`, ej. `guason_fumado/`) o (2) animación tradicional por código (elegir estilo de la tabla). Otros estilos: noir a color/feudal (`docs/estilo_noir_color.md`, `got_joffrey/`, `sociedad_1200/`), rayos X tecno (`docs/estilo_rayosx_tecno.md`, `mods_ia_fusion/`), **terror CRT** = terror de videojuegos en 2D oscuro (12-oct-2026): cuarto a oscuras cuya única luz es una tele CRT dibujada; el gameplay de yt-dlp SIEMPRE dentro de la tele (curvatura, scanlines, VHS) y la corrupción se sale al cuarto; voz David de LogIA + Lyria de terror (`videos/terror_ben_drowned/`, kit en `nucleo/terror_*.py`, `docs/estilo_terror_crt.md`; canal `cronicas_gaming`), boceto en bucle (`docs/estilo_boceto_gota.md`), guache/meme (`docs/estilo_guache_meme.md`), cartoon90 (`docs/estilo_cartoon90.md`, `gato_cobarde/`; se entrega con preview, sin renderizar), **anuncio de app** = la interfaz de una app del usuario dibujada por código con sus colores/fuente/textos reales (13-oct-2026; `docs/estilo_app_promo.md`, `videos/duo_promo/`; sin URLs provisionales: CTA de tiendas; variante **anuncio de negocio con SUS videos reales + su música separada con Demucs**: `videos/duos_promo/`, § 7), **grabado de peste** = danza macabra en tinta sobre papel dentro de un ESPACIO 3D dibujado a buril (14-oct-2026; `nucleo/grabado.py` + `grabado_3d.py`, `docs/estilo_grabado_peste.md`, `videos/wow_tres_noches/look.py`). **Línea blanca + neón** = secuencia Flow con efectos: grabado en línea blanca sobre negro con UN elemento en neón amarillo que palpita por código (FX `neon`), palabras clave gigantes al centro (16-oct-2026; `docs/estilo_linea_neon.md`, `videos/freno_enojo/`). **Anime vivo** = drama adulto en anime con IMÁGENES de Flow (0 puntos) + ediciones de boca/ojos y animación limitada por código (6-nov-2026; `nucleo/anime_vivo.py`, `docs/estilo_anime_vivo.md`, `videos/llamada_anime/`; aprobado por el usuario en la tele). **Pegatina Flow** = Flow pinta escenarios vacíos y hojas de personajes (con sus ciclos de caminar/correr/galopar EN LA MISMA IMAGEN) y utilería; el código las recorta y anima como pegatinas con parallax (20-oct-2026, idea del usuario; `nucleo/pegaflow.py`, `docs/estilo_pegatina_flow.md`, prueba `videos/jalpa/`). **Línea 3D** = transmisión de lanzamiento en alambre blanco sobre negro: 3D real con cámara en perspectiva (globo con costas, cohete por partes, trayectorias, mapa OSM), HUD de misión con reloj T+ anclado a la voz y tiempos oficiales (13-nov-2026, prueba sin canal para cohetería; `nucleo/linea3d.py` + `linea3d_cohetes.py`, `docs/estilo_linea3d.md`, `videos/cohete_crs30/`). **Toda lámina con profundidad, nunca paneles planos sobre un fondo («parece página web», el usuario, 14-oct)**. **Análisis táctico** = una jugada de esports/deportes explicada como en la NFL: UN clip del VOD que se pausa, rebobina y va en cámara lenta (FX `video` con `vel`), telestrador (anillos, flechas, foco) y mapa táctico 3D con fichas reales (26-oct-2026, prueba sin canal; `nucleo/mg_tactica.py`, `docs/estilo_analisis_tactico.md`, `videos/lol_worlds_tl_al/`); **la jugada más importante, en 3D con three.js (27-oct-2026): `nucleo/tactica3d` (mapa con relieve, rutas, intenciones, niebla, posiciones medidas en el minimapa; ej. `videos/lol_worlds_2026/j6_3d.py`)**.

### R40 · Arranque rápido de video dibujado por código

## Arranque rápido de video dibujado por código
Vertical: `FORMATO = "vertical"` (1080x1920, `GAP = 0.16`). Escena que dibuja el cuadro entero: `Mundo(Escena)` con `render(self, lz, t)` → float32 HxWx3 0..1, `CLASES`, `TRANSICIONES = [("continua", 0.5)] * (n-1)`, `ESTILO_VISUAL = "documental"`. Voz ElevenLabs, SFX fuera del motor, Lyria, `pix.ww`, video real con yt-dlp: ejemplo completo `videos/mods_ia_fusion/` y `docs/estilo_rayosx_tecno.md` (grep, no lectura entera).

### R41 · Índice de docs

## Índice de docs (solo cuando haga falta)
`docs/flujo_produccion.md` (núcleo, etapas, render, disco) · `docs/estilo_envivo.md` (**EN VIVO**: directo generado y editado en tiempo real, Tamriel; 4-nov-2026) · `docs/voz.md` (leer ANTES de `voz`) · `docs/apis.md` (qué API para qué y saldos) · `docs/musica_biblioteca.md` · `docs/publicacion.md` · `docs/sesiones.md` · `docs/estudio.md` (Estudio comercial, `fab.py estudio --abrir`) · `docs/panel.md` · `docs/estilo_*.md` · `BITACORA.md` (calendario; historial en `docs/historial.md`) · `docs/reglas_globales_completas.md`.

### R42 · Comandos esenciales (lista completa)

## Comandos esenciales
```
python fab.py estado [v] | continuar [texto] | canales [--actualizar] | ideas [<canal>] [--actualizar] | estadisticas [--actualizar]
python fab.py <v> voz | seleccionar | tiempo | comprobar | musica | sfx | mezcla | video | final | verificar | todo
python fab.py <v> montaje   videos por código: borradores por escena para el 🎞 Montaje del panel (el usuario lo prefiere a la vista previa, 20-oct)
python fab.py biblioteca sugerir <v> | buscar <texto> | usar <id> <v> <tramo> | ver <id> | catalogar | sfx buscar <texto>   música/SFX ya pagados
python fab.py <v> escena <id> t1 t2 ...   hoja de prueba (previews/esc_<id>.jpg; MÍRALA)
python fab.py <v> video --hasta <s> | --rehacer 270-280   luego `final`; antes de --rehacer tras editar código: «conservar» en el panel
python fab.py nuevo <v> [--secuencia]  |  <v> fx [--seco|hoja]  |  <v> limpiar (al aprobar)
python fab.py limpiar --publicados [--borrar]   disco: borra videos y mezclas .wav de los YA públicos (conserva proyecto, imágenes, Lyria y voz; registro en E:\FabricaAnimaciones\_limpieza_publicados.txt; 22-oct; `--conservar-master`, `--dias N`; corre sola en cada `buenosdias` con `--dias 2`, 25-nov)
python fab.py yt canales | metricas <alias> 90 | videos <canal> | subir <v> <canal> private | aplicar | publicar
python fab.py envivo [canal] [--tema "…"] [--modelo sonnet|haiku]   DIRECTO que se genera solo (clips, pegatinas, fichas del kit del canal, voz de Windows) y cambia de tema al vuelo: pantalla :8790/?auto=1 (OBS) + panel :8790/admin (chat en vivo que la IA clasifica y contesta, comentar como espectador, el chat cambia el tema cada 3 min; ≈ 6-8 US$/h equivalentes del plan MAX con sonnet) (4-nov-2026; docs/estilo_envivo.md)
python fab.py tele [aviso "t" | video <v> [avance|master|montaje] [--pregunta "¿…?" --opciones "A|B" --esperar 900] | preguntar | tablero | respuestas]
    el Google TV de la casa (app Puente TV, D:\PuenteTV; 4-nov-2026): avances/montajes con audio y DECISIONES con botones del control; `avisar` se copia ahí solo. docs/tele.md
python fab.py panel --abrir   (NUNCA detenerlo ni matarlo con los python; lanza renders siempre con fab.py) · lienzo v2 (canvas con todo lo producido + CPU/RAM/GPU/procesos): /v2 o `--lienzo` (docs/panel.md) · lo que hace el agente, animado en bucle: /v2/vivo[?video=<v>]
python fab.py compartir [--subir <url .git>]   copia SIN tus canales para otra persona (motor + estilos + código de 28 ejemplos) en E:\FabricaCompartida; nombres de canal → etiquetas neutras, revisa fugas antes de subir; su CLAUDE.md/LEEME en `compartir/` (22-oct). Si mejoras un estilo o añades uno nuevo, añade su ejemplo a `EJEMPLOS`/`DOCS` de `nucleo/compartir.py` y su fila a `compartir/CLAUDE.md`
python fab.py amaya [--abrir]   ESTUDIO AMAYA (10-nov-2026): app Android de su hija para crear videos hablando con Claude (servidor :8795, llave propia que solo abre clicknbusiness.com.mx/amaya/, APK `nucleo/amaya/android/construir_apk.py`, datos en amaya_estudio/ fuera de git; 3 pestañas, estilo y voz FIJOS de Amaya Vibes; videos `amaya_*` que sube papá desde la PC, nunca la producción; docs/panel.md § «Estudio Amaya»)
python fab.py panel --remoto   el lienzo en el celular fuera de casa: puerta con clave + túnel ngrok; dirección fija https://clicknbusiness.com.mx/fabrica/ (`--tunel cloudflared`, `estado`, `parar`; docs/panel.md § «Panel remoto»)
    **app del teléfono (28-oct):** panel de estatus `clicknbusiness.com.mx/panel/`, **En vivo (robots trabajando, 30-oct) `…/vivo/`**, **La Aldea** (RTS tipo Age of Empires: cada video = obra; aldeanos y constructores asignables) `…/juego/`, Fábrica 3D `/fabrica3d`, APK Android con «📲» en el panel (`python nucleo/app_movil/android/construir_apk.py --nota …`); aviso «Actualización» al entrar = subir `web.version` + notas en `nucleo/app_movil/version.json`; `nucleo/app_movil/`, docs/panel.md § «App del teléfono»
```

### R43 · Disco, git, entorno, entrega y Facebook

## Disco, git y entorno
- Lo pesado vive en `E:\FabricaAnimaciones` (junctions; E: debe estar conectado). C: casi lleno: un video de 3 min ≈ 1,5 GB temporales. `final` conserva `segmentos/`.
- Antes de un render largo pide cerrar `chatterbox_server.py` y `app.py` (~8 GB c/u). `fab.py <v> video` usa `nucleo/render_seguro.py` (26-nov): arranca con ≤ 4 procesos, sube hasta `--procs` (12) según lo que mide, se pausa si falta RAM y repite segmentos trabados; detalle en `docs/flujo_produccion.md` § Optimización. Voz (Chatterbox) y render NO a la vez.
- Git: solo código/config; NUNCA `canales/youtube_client_secrets.json`, `canales/tokens/`, métricas, voz/audio/render. `git status` antes de commit; commit en español; `git push`.
- Comandos largos (> ~8 KB) fallan en Windows: escribe archivos con Write/Edit.
- Python 3.10, Chatterbox `C:\chatterbox\repo`, voces `C:\chatterbox_voices`, ffmpeg `C:\ffmpeg\bin`, RTX 4060 8 GB. No borrar `~/.cache/huggingface/hub`.
- Entrega: `videos/<v>/salida/*_MASTER.mp4` (1080p) + `.srt`. **Render terminado = SUBIR Y PROGRAMAR sin preguntar, en CUALQUIER canal (el usuario, 20-oct-2026):** tras `final` + `verificar` + rigor del MASTER sin bloqueos → `yt subir <v> <canal> private --publicar <ISO del hueco de `canales --actualizar`>`, registrar y decir fecha. Preguntar solo para hacer público YA o `--forzar`. Detalle: `docs/publicacion.md` § «render terminado». **Bitácora Perdida y Cronopapel (el usuario, 22-oct-2026): además, a Facebook «Historias Perdidas de México» y PUBLICADO AL INSTANTE aunque en YouTube quede programado** (`C:\PaginaFace\pagina.py --pagina historias_mx`, tipo `video`, `programar --ya`; copia comprimida < 1 GB; receta en `docs/publicacion.md` § «Facebook»).

### R46 · NINGÚN COMENTARIO DOS VECES, NI EN PANTALLA NI EN LA VOZ (REGLA DE ORO, 26-nov-2026)

- **El usuario (26-nov-2026), todos los canales:** «recuerda no repetir comentarios, ponlo como regla de oro, porque esa corrección de skaal que dices ya se dijo en un video». Caso: para `tes_pierdes_siempre` se propuso decir en la voz la corrección de @sinnombre5459 (Hermaeus Mora cobra con los secretos de los Skaal), que ya se había dicho en `tes_reina_loba`; el candado del 5-nov solo miraba las pegatinas `com_<id>.png` y la voz citaba sin pegatina. Además, @REaPEK.papulol ya había sido agradecido en `tes_builds_rotas` con otro comentario.
- **Qué no se repite:** (1) el MISMO comentario, en pantalla o citado por la voz; (2) la misma corrección o respuesta, aunque venga de otra persona (si ya se corrigió, no se vuelve a decir); (3) agradecer otra vez a la misma persona, aunque sea por otro comentario (variedad: hay muchos comentarios nuevos). Una crítica nueva de alguien ya citado solo entra si el usuario lo pide.
- **Cómo se comprueba (código, `nucleo/comentarios.py`):** `usos()` junta lo usado en TODOS los `videos/*` (pegatinas `com_`, ids en guion.py/efectos.py/ESTADO.md y los @autores del guion.py); `python fab.py yt comentarios <canal>` marca ✗ lo ya usado; `yt comentario` rechaza un id usado y avisa ⚠ si el autor ya salió; **`python fab.py yt repetidos <v>` antes de `voz`** (y `chequeo` lo corre solo) revisa ids y @autores del guion del video contra los demás. Antes de elegir, además, `grep -il "<tema de la corrección>" videos/<prefijo del canal>_*/guion.py`.
- Suma a R18 (comentarios), no la sustituye.

### R45 · INVESTIGACIÓN ANTES DE CADA VIDEO: lo nuestro × el mundo abierto (REGLA DE ORO, 26-nov-2026)

- **El usuario (26-nov-2026), primera aplicación en Crónicas del gaming:** «antes de crear un video o cuando yo te diga que hagamos un video, tienes que hacer ese proceso primero de investigación, combinando los datos que nos funcionan en el canal con los datos del mundo abierto, o sea, de los demás canales y videos». Suma a R11 (no la sustituye) y vale para TODOS los canales.
- **Cuándo:** antes de proponer tema y SIEMPRE que el usuario diga «hagamos un video» (de cualquier canal), antes de `fab.py nuevo`. Si el usuario ya trae el tema, la investigación decide ángulo, título y duración, y si los datos van en contra se le dice ANTES con números y una alternativa (R05); él decide.
- **Pasos (≈ 10-15 min; detalle en `docs/que_funciona.md`):**
  1. **Lo nuestro:** `python fab.py yt metricas <alias> 90` (vistas, % visto y curva por video, fuentes, BÚSQUEDAS que nos encuentran, público) + sección 1 de `fab.py ideas <alias>` (× sobre la mediana por video y por formato). Sacar: qué temas, ángulos, títulos y DURACIONES ganan y cuáles fallan; qué buscan todavía y no tiene video público.
  2. **El mundo abierto:** `python fab.py ideas <alias> --actualizar` si el informe tiene > 7 días (nuestra cuota de la API, ~750-1 000). Canales EN ESPAÑOL del nicho con `competidores` fijos en `canales/<alias>.json` (≥ 5) y búsquedas que cubran todo el nicho, no solo el último juego. Extra si quedan créditos: Nexlev (50 llamadas/semana) y vidIQ (`vidiq_outliers`, `vidiq_keyword_research`); no son imprescindibles. Se mira el × sobre la mediana de cada canal, vistas/día, duración y si el canal es chico (replicable).
  3. **Cruzar:** señal de TEMA = el mismo tema despega en ≥ 2 canales de fuera; señal de FORMATO = un canal lo repite con éxito. Gana el tema que tenga señal fuera Y encaje con lo que ya nos funciona (nuestro público, nuestras búsquedas, nuestra duración buena). Una señal solo de fuera en inglés = hueco en español (anotarlo como tal).
  4. **Escribir** en `canales/formula/<alias>.md` § «FÓRMULA VIGENTE» con fecha: tabla de lo nuestro, lo de fuera con enlace y ×, la fórmula del cruce, «Evitar» y la hipótesis siguiente.
  5. **Proponer 3 temas**, cada uno con referencia NUESTRA y de FUERA con su ×, y la UNA variable que cambia. Al subir, `formato` y `prueba` en `publicados`; a los 7 días, registro (R11).
- **Prohibido** arrancar guion, voz o Flow de un video nuevo sin este paso hecho en los últimos 7 días para ese canal (el § «FÓRMULA VIGENTE» lleva la fecha). Si una herramienta de fuera no responde (límite, créditos), se dice y se sigue con `ideas`; no se inventan cifras.
- Primera aplicación: `canales/formula/cronicas_gaming.md` § «FÓRMULA VIGENTE — investigación del 26-nov-2026».

### R46 · Secretos y mitos DE VERDAD (26-nov-2026)

- **SECRETOS Y MITOS DE VERDAD, TODOS LOS CANALES (el usuario, 26-nov-2026, al ver `oot_mitos_reales`):** «cuando hables de secretos o este tipo de cosas, que sean secretos de verdad o mitos de verdad… ese de las gallinas no es como tal un secreto, un mito, porque es algo que todo el mundo comprobó, es como algo muy obvio». Un puesto de una lista de **secretos / mitos / cosas que ignoraste / curiosidades ocultas** solo entra si la mayoría de los jugadores **NO lo sabía o NO lo comprobó jugando normal**: hace falta una versión concreta (1.0 frente a 1.2), un texto o diálogo escondido, datos del código o de una beta, un truco poco conocido, una entrevista o un libro oficial, o algo que la comunidad debatió años sin resolver.
- **No cuentan:** mecánicas que cualquiera ve en su primera partida (los cucos que se vengan, Navi que dice «¡Hey!», el reloj de 3 días), datos de la caja o del tráiler, y lo que sale en un tutorial. Si el tema pide un dato así para dar contexto, va como contexto, no como puesto numerado.
- **Cómo se aplica:** en el encargo de investigación (agente o propio) se pide explícitamente este filtro, y cada candidato lleva una línea «¿lo sabía el jugador normal?» con su respuesta y por qué; los que respondan «sí» se descartan antes del guion. Al revisar el guion, preguntarse por cada puesto: «¿alguien que jugó el juego de principio a fin se sorprendería?». Si no, fuera.
- Primer caso: puesto 11 de `oot_mitos_reales` (los cucos vengadores). Se quedó en ese video porque ya estaba montado; no se repite.

### R44 · Tarjetas con cara y mapas originales con íconos (25-nov-2026)

- **PERSONAJE EN TARJETA = SE LE VE LA CARA (REGLA IMPORTANTE, el usuario, 25-nov-2026, todos los canales):** «cuando muestres personajes así en tarjeta asegúrate siempre que se le vea la cara, ponlo como regla importante» (tarjeta del Señor gólem Argelmach cortada en el torso en `wow_ruta_profesiones`). Retrato de cuerpo entero → recorte de cara y hombros (`caras/<slug>.png`, helper `Fc()` en los efectos de Warcraft); los motores del kit (oro, madera, mapas) recortan desde arriba. Se revisa cada tarjeta de personaje en la hoja de `FAB_FX_FINAL=1 fab.py <v> fx hoja` antes del render.
- **MAPAS DE JUEGOS = EL MAPA ORIGINAL, CON ÍCONO EN CADA PUNTO (el usuario, 25-nov-2026):** «mostrar siempre el mapa original, solo cambiando trazos, líneas, pines y cuadros de texto» y «siempre que hables de ítems, personajes… en un mapa pon su ícono (flores, menas, personajes)». Nada de filtros que tiñan el mapa (sepia, azul holograma); la variedad va en trazo, pin y cuadro de texto (`mg_wow.ruta(variante=…)`, oro, madera). Detalle del kit: `nucleo/mg_wow_estilos.py` (mapa_e).


### R47 · Prompts y consistencia en Google Flow (27-nov-2026, TODOS los proyectos con Flow)

Pedido del usuario: «investiga cómo estructurar el prompt para aprovechar al máximo Flow… para que lo apliques en este y los
demás proyectos». Receta completa con fuentes oficiales en `docs/flow_prompts.md`. Resumen: video con **Omni 1.2 Flash a 360p**
(1 punto/s; Veo 3.1 Fast/Quality y Omni 1.1 se retiran el 5-dic) y reescalado gratis a 1080p; cada ingrediente subido se
**renombra** en Flow y se cita en el texto con **`@nombre`** diciendo su papel («@x is the face», «@y is the real location»);
estructura cámara+sujeto+acción+contexto+estilo con bloques `[0-3s]`, diálogo entre comillas con idioma y tono, `SFX:`,
`Ambient noise:`, `No music`, «Do not add subtitles, captions, on-screen text»; **consistencia**: Ampliar para seguir el mismo
plano, «Guardar cuadro» → Fotogramas para cortar a otro plano (idea del usuario), primer+último cuadro para transformaciones, y
las mismas imágenes de cara/vestuario en cada clip (un cuadro limpio del propio clip 1 sirve de referencia de vestuario).
Primera aplicación: `videos/campana_dc_superdaniel/`.

### R48 · ≥ 3 ANIMACIONES NUEVAS EN CADA VIDEO (REGLA DE ORO, 30-nov-2026, TODOS los canales)

- **El usuario (30-nov-2026), tras ver los kits de prueba de Mil por Minuto:** «no te limites a solamente ese kit… cuando se
  requiera presentar algún dato o alguna información, siguiendo la línea del kit que ya se tiene, proponer una nueva animación…
  Siempre debes de estar proponiendo mínimo 2 o 3 propuestas nuevas de animación en cada video nuevo. Y esas propuestas nuevas
  las puedes más adelante repetir o reciclar en futuros videos. Esta regla aplica también para los demás canales… Warcraft,
  Runa Caída, Call of Duty, todos… adaptado a los colores y estilos del canal».
- **Qué pide:** en CADA video nuevo de CUALQUIER canal, **mínimo 3 animaciones NUEVAS** (formas de presentar un dato, una
  comparación, un proceso, un lugar, una cita…) que no existan aún en el kit del canal. Mismo acabado del kit (sombras, brillo,
  entradas con rebote, cámara) y la paleta/estilo del canal (madera y oro de Warcraft, Profeta de Runa, Tamriel, CoD…).
  El kit es el PISO, no el techo: nada de armar un video solo con piezas ya vistas.
- **Cómo se aplica:**
  1. Al planear los efectos (antes de `fx`), mirar el catálogo del kit del canal y elegir ≥ 3 momentos del guion donde una
     animación nueva cuente mejor el dato que las que ya hay. Ideas de arranque en `docs/estilo_mg_docu.md` § «Banco de ideas».
  2. Programarlas como función reutilizable en el kit del canal (p. ej. `nucleo/mg_docu.py`, `mg_planta.py`, `mg_wow_estilos.py`,
     `mg_tes.py`…), no como código suelto del video.
  3. Anotarlas en el `ESTADO.md` del video, sección **«## Animaciones nuevas»** (nombre, función, en qué segundo sale), y añadirlas
     al catálogo del doc del estilo, para reciclarlas en videos siguientes.
  4. Revisarlas en su cuadro final (`FAB_FX_FINAL=1 fab.py <v> fx hoja`, regla de oro 8) como cualquier otro efecto.
- **Ampliación (el usuario, 30-nov-2026, tras ver la prueba de las 10 ideas):** «no hay que reciclar tanto las animaciones, sino
  siempre estar proponiendo nuevas animaciones, tanto con el estilo [del canal] y de los demás canales» y «mezclarlo con videos
  de YouTube… que no sea siempre animación».
  - **Reciclar poco:** una animación del kit puede volver, pero con otro dato, otro acomodo o una variante de color; NUNCA la
    misma escena idéntica que salió en los 2 videos anteriores del canal. Las ≥ 3 nuevas se cuentan aparte.
  - **Se vale cruzar estilos:** una idea nacida en un canal (p. ej. la carrera de barras de Mil por Minuto) se adapta a otro
    canal con SU paleta y su acabado (madera y oro de Warcraft, Profeta de Runa…).
  - **Mezcla con clips reales:** en los canales SECUENCIA YT la base siguen siendo los clips reales de YouTube del tema; la
    animación entra donde hay un dato, un proceso, un mapa o una comparación que el clip no muestra. Nada de videos de pura
    animación: no más de ~20 s seguidos de MG sin un clip real, y lo que la voz nombra se ve en clip siempre que exista (R34).
- Suma a la REGLA DE ORO de `tes_secretos_40` (punto 4, «MG nuevos repartidos desde el gancho»): ahora con número mínimo y con
  la obligación de dejarlas en el kit.
- Origen: kits de prueba `canales/arte/mil_por_minuto/prueba_docu/` (demo 1: gráficas y conectores; demo 2: mapas; demo 3: las
  10 ideas de dinamismo; demo 4: líneas de producción 2D), motor `nucleo/mg_docu.py`.


### R49 · NOTICIAS FRESCAS: máximo 3 días; si no hay, polémica o personaje (REGLA DE ORO, 30-nov-2026, canales con noticias)

- **El usuario (30-nov-2026), cuando Claude propuso para Crónicas de ligoleyen el despido de Perkz (5-nov, 25 días antes):**
  «no dar noticias tan viejas… ya es de hace un mes, obviamente no iba a tener vistas… Si vas a dar una noticia, que sea algo de
  pocos días. Yo diría que máximo 3. Y si no hay noticias buenas, pues propones un tema que genere polémica».
- **Prueba con datos (canal de LoL, nov-2026):** «¿Dónde cayó Doran?» salió 5 días después de la noticia → 1,35 mil; New Dawn
  7 días tarde → 70 vistas y a privado; el 1.er resumen de fichajes, al día → 22,7 mil.
- **Qué pide:** si el GANCHO de un video es una noticia (fichaje, anuncio, parche, lanzamiento, escándalo, filtración), el hecho
  tiene **≤ 3 días** el día que se PROPONE el tema, y se publica lo antes posible (mismo día o al siguiente).
  - Cada tema propuesto lleva la **fecha del hecho** y su edad en días («Kiin a HLE: 26-nov, hace 4 días»).
  - Noticia de 4+ días: NO va como gancho. Solo entra como dato dentro de un video de personaje, polémica o análisis.
  - **Si no hay noticia buena de ≤ 3 días** → proponer un tema de **polémica o personaje** que no dependa de la fecha (para LoL:
    el estilo ElMillor 60 mil, «la maldición de Chovy» 76 mil), y comprobar que no esté exprimido en español (R45).
- **A qué canales aplica (solo si aplica):** los que viven de la actualidad: Crónicas de ligoleyen, Crónicas de Warcraft
  (parches, anuncios de Blizzard), Expediente 141 (anuncios de CoD), Radio Yermo / Tamriel / Runa / Crónicas del gaming cuando
  el gancho sea un anuncio, T Menos Cero (lanzamientos), LogIA, Edsonxn, Noticias de Juchipila y los reels de Juchipila.
  **No aplica** a lore, historia, ciencia, fábricas ni listas atemporales (Bitácora, Cronopapel, Kuriox, Mil por Minuto, Gaia…).
- **Cómo se comprueba:** en la investigación R45, buscar en YouTube con el filtro «esta semana» o «hoy» (`sp=EgIIAw%253D%253D` /
  `sp=EgIIAg%253D%253D` con yt-dlp) y en medios del tema (Sheep, Dexerto, Wowhead…) con la fecha a la vista.

### R50 · Comentarios en pantalla: SÍ, pero con algo dentro; sin anunciar la pausa (30-nov-2026, canales que leen comentarios)

- **Origen:** el usuario (30-nov-2026) pidió analizar si mostrar tantos comentarios baja la retención, sobre todo en Warcraft, y
  «aplica lo que consideres mejor». Análisis completo: `docs/analisis_comentarios_retencion.md`.
- **Datos (26 videos, 94 tramos; pérdida por minuto vs los 90 s de alrededor):** Overgear ×5.17 (control: el método detecta lo que
  se salta) · bloque de GRACIAS ×1.33 (12/25 peores) · tarjeta suelta dentro de un punto ×1.20 · CRÍTICA + burla **×0.65** (retiene
  mejor que el contenido). Costo total por video: mediana −0.8 % (nada). Peor zona: minuto 5-12 (×1.11). Con comentarios suben
  comentarios/1000 vistas (WoW 0.4→1.3, Tamriel 1.3→2.5) y suscriptores/1000 (WoW 0.9→3.2, Tamriel 1.6→6.9); correlación.
- **Qué pide (no se recorta la cantidad: cambia la forma):**
  1. **Críticas con burla (§R18): igual que siempre**, 2-3 por video; son de lo que mejor retiene.
  2. **Los ≥ 4 agradecimientos de §R18 van con algo dentro:** una anécdota concreta del jugador, un remate o una respuesta personal
     («Sakaan, ese es el mejor cumplido que nos pueden hacer»). Un elogio solo («buen video», «mejor voz») no entra solo: se junta
     con uno que tenga historia o se responde con un chiste. **Mejor repartidos como tarjetas dentro de los puntos** (justo
     después del dato que el comentario elogia o pidió) que en un bloque aparte.
  3. **Prohibido anunciar la pausa:** nada de «Antes de seguir, gracias…», «Y antes del número nueve, otra tanda de comentarios…»,
     «aquí quiero parar un momento». Se entra directo al comentario («Alan va despacio, descubriendo el mundo…»).
  4. **Sin relleno:** «todos se leen y se toman en cuenta para mejorar» se dice UNA vez por video, en el cierre (sustituye al
     recordatorio en cada bloque de §R18 / estilo § 2b).
  5. **Cada bloque de gracias ≤ 25 s y cierra con gancho al siguiente punto** («Y ahora, a la zona que casi nadie de la Alianza
     conoce»).
  6. **Nunca pegado a Overgear** ni a otro tramo que no sea contenido (primera_semana: gracias tras Overgear = ×5). Entre el minuto
     5 y el 12, solo un comentario gracioso o una crítica con burla.
- **Cómo se comprueba:** en el guion antes de `voz` (buscar «antes de seguir», «otra tanda», «todos se leen»); tras 7-10 días de
  publicado, `python nucleo/ret_comentarios.py <alias>` mide cada tramo del canal contra su alrededor; si un tipo de tramo pasa de
  ×1.5 en la mediana, se ajusta esta regla.

### R51 · Kit ATLAS 3D: el kit es la BASE, Claude DIRIGE cada escena (REGLA DE ORO, 2-dic-2026, todo video con el kit)

Palabras del usuario: «debes seguir la referencia del kit, pero no limitarte a solo esas animaciones; debes proponer siempre nuevas animaciones según lo pida el guion… el kit o estilo es la base, pero Claude toma la dirección y propone nuevas y mejores formas de presentar cada escena». Sobre el corte de montaña repetido en 6 tomas de `wow_bandas_9dic`: «me las has reciclado mucho… hablas de Illidan dentro de una montaña y no era así». Aclaración: «no reciclar la escena; modelos, PNJ y esas cosas sí». Sobre el estandarte improvisado en la referencia: «ese tipo de improvisaciones las necesito de ti».
- **Por toma:** ¿qué tiene que VER el espectador en esta frase? Diseñar para ESE lugar u objeto (su forma real: mapa del juego, wow.export, wiki) e improvisar ≥ 1 elemento propio según la voz.
- **Nunca se recicla** la forma de una escena 3D (escenario, corte, maqueta, composición) dentro del video ni entre videos. Los modelos del juego sí se reutilizan.
- **3D solo cuando hace falta** (~5 % del video en la referencia), en dos modos:
  - el **diorama** del mapa original, que sube y vuelve al papel con su textura original (capa `diorama`);
  - el **mundo real** de wow.export, donde importa la forma verdadera (capa `mundo`).
- La base de toda vista son los mapas ORIGINALES del juego, con su texto, con cámara inclinada, cercana y con profundidad de campo (`desenfoque`).
- **Clips REALES del juego en todo video con el kit, en CUALQUIER canal (3-dic-2026; primero para Radio Yermo el 2-dic).** Palabras del usuario: «también debes incluir videos reales del juego cuando se requiere, así como le di la instrucción al canal de yermo; también lo mismo aplica cuando queramos hacer video con este kit para cualquier otro canal».
  - Escenas del mismo juego con yt-dlp, de dos formas: intercaladas a pantalla completa cuando la voz cuenta un suceso, o integradas sobre el mapa (en la losa o en la interfaz anclada).
  - Como mucho ~20 s de animación sin clip.
  - Detalle en `estilo_atlas3d.md` U13.
- **Glow alrededor de la zona con foco (regla del usuario, 2-dic-2026).** Para qué, en sus palabras (anotadas en `capaLosa` de `nucleo/atlas3d/atlas.js`): «que el espectador sepa a qué zona ver». Resaltar es LEVANTAR y BRILLAR la zona de la que habla la voz (`losa` con `brillo`, encendido por defecto; `brillo: false` no se usa en la zona con foco), nunca oscurecer el resto. **Máximo 3 losas arriba a la vez**: al pasar a otra zona, la anterior se hunde. El glow crece con `elev` (con `elev` 0 no hay halo). `nucleo/atlas3d/chequeo.py` (punto 7) avisa de losas sin glow y de más de 3 arriba.
- **El fondo es el mapa ORIGINAL del juego, con sus LETRAS GIGANTES; el detalle y el 3D solo en la zona que se resalta (regla del usuario, 2-dic-2026).** Al ver Kalimdor con todas las zonas en relieve y cada una de un color: «se ve feo… hay que manejar el mapa ORIGINAL de Kalimdor, el que es como amarillo, de mapa viejo. Y solo cuando hablemos de las zonas importantes pasas al mapa 3D: el mapa de zona con su textura original SOBRE el mapa original». Con un cuadro de la referencia: «mira, el mapa es el del juego original».
  - La vista general es el papel del continente PLANO y algo apagado (`mapa` con `relieve` 0, `gris` .25-.3). **Las letras gigantes del continente NO se borran**, aunque salgan cortadas (la referencia muestra «…RN KINGDOMS»); en el `papel.py` de cada video, `BORRAR_LETRAS = False`.
  - Nada teñido (sepia, holograma) ni `gris`/`oscuro` > .5 (§R44). Prohibido subir el mapa ENTERO en relieve o colorear las zonas a mano: solo sube la zona que nombra la voz, con SU mapa de zona original como textura. `chequeo.py` avisa del mapa entero en relieve y del mapa tapado.
- **2D → 3D → 2D, sin corte: al alejarse, vuelve al mapa 2D ORIGINAL con su textura original (regla del usuario, 2-dic-2026).**
  - Diorama: `relieve` 0 → 1 → 0. Con relieve 0 es idéntico al mapa (misma textura, mismas u,v): los árboles se encogen y la pintura vuelve al papel.
  - Mundo real: el papel (`mapa`) baja `op` 1 → 0 y la recupera al final mientras el mundo baja; por eso un `mundo` lleva SIEMPRE una capa `mapa` debajo.
  - Ninguna toma termina en 3D; las losas se hunden (`elev`, `sale`, `op` → 0). `chequeo.py` (punto 3) avisa si una toma termina en 3D o si un `mundo` no tiene `mapa` debajo.
- **El kit Atlas se FUSIONA con el kit de Warcraft vigente, no lo sustituye (el usuario, 2-dic-2026: «fusiónalo con nuestro kit actual»).**
  - El video sigue siendo SECUENCIA YT con clips reales: como mucho ~20 s seguidos de animación sin un clip real (§R48), y lo que la voz nombra se ve en clip siempre que exista (§R34).
  - El resto de la animación sale del kit de Warcraft: `nucleo/mg_wow.py` + `nucleo/mg_wow_estilos.py` (original, pergamino, oro y piedra, madera; mapas con `mapa_e`, el original sin teñir y con ícono en cada punto, §R44), tooltips de Wowhead, comentarios (§R18, §R50) y Overgear.
  - Las tomas del Atlas entran en `efectos.py` como FX `video` a cuadro entero, al principio de `FX`. Encima solo van pegatinas PEQUEÑAS (`pt()`, arriba a la derecha) o la capa 2D anclada de `nucleo/mg_atlas.py` (`anclas.json` del render); nunca mapas ni pantallas que tapen la toma.
  - Las ≥ 3 animaciones nuevas del video (§R48) pueden ir en `mg_wow` (en `wow_bandas_9dic`: `gema`, `reputacion`, `fases`, `sellos`) o como capa nueva del Atlas. Ejemplo de la fusión: cabecera de `videos/wow_bandas_9dic/efectos.py`.
- Detalle: `docs/estilo_atlas3d.md` § 1 «REGLAS DEL USUARIO» (U1-U12, con estas reglas como U2-U4), § «REGLA DE ORO» y § «DOS MODOS DE 3D»; análisis de la referencia en `docs/referencia_azeroth_mapped_out.md`.

- **Plano lejano o medio = mapa de la TECLA M, no el terreno real (regla del usuario, 3-dic-2026).** «Para tomas así de alejadas es mejor usar el mapa de la zona, el mapa 2D plasmado en 3D… el que ve cuando aprieta la tecla M… El 3D solo… cuando nos vamos a meter ya dentro del mapa de muy cerca». Losas y zonas lejanas/medias = mapa ORIGINAL de zona con sus letras, plano o relieve suave del dibujo; nunca minimapa/terreno de wow.export, `*_3d_alt` ni relieve real fuerte. Detalle: `docs/estilo_atlas3d.md` U14.
- **Fondo = mapa M del CONTINENTE tal cual; foco = mapa M de la zona (regla del usuario, 3-dic-2026, U15).** «Esos mapas del fondo… no los uses, son malos, no es el original. Quiero el original del juego cuando aprietas M y ves el mapa general de Kalimdor; para fondo usa ese y luego para foco ya el de la zona… el de texturas más planas». El fondo de continente/región es el pergamino plano del mapa M del continente con todas sus letras en el idioma del canal, sin teselas, relieve ni sepia mezclados; encima, la losa de la zona con su mapa M. Detalle y fuentes: `docs/estilo_atlas3d.md` U15.

### R52 · FLUJOS MULTIAGENTE AUTOMÁTICOS POR PASO (autorización permanente del usuario, 2-dic-2026, TODOS los canales)

- **⚠ ENMIENDA 4-dic-2026 — MULTIAGENTE APAGADO (manda sobre todo lo de abajo; el usuario: «Hazlo así»):** con los datos de 2 días los flujos no se pagaron: del 24-nov al 1-dic, ~70 M-eq de consumo por día y ~2,4 videos largos subidos por día; del 2 al 4-dic, ~316 M-eq por día (×4,5) y 1 video por día (la mitad del aumento fueron los flujos, la otra mitad el Kit Atlas 3D, que llegó el mismo día); la semana llegó a 93 % el 4-dic. Desde ahora:
  1. **No se lanza ningún flujo por cuenta propia**, salvo `investigar-video` (1,7 % del consumo; de ahí salieron los temas de Villanos y Runa). `revisar-antes-de-render`, `revisar-master`, `disenar-tomas-3d` y `animaciones-nuevas` quedan APAGADOS (scripts guardados en `.claude/workflows/`, con «APAGADO» en su `whenToUse`): solo si el usuario los pide por nombre.
  2. **Revisión sin tokens:** `fab.py <v> chequeo` corre `nucleo/detectores.py` (ffmpeg en CPU: negro ≥ 0,3 s, congelado ≥ 2,5 s y franjas de cine estables en cada clip de `medios/`, descontando los que ya tienen `recorte_por`/`_recorte.json`) y `fab.py <v> verificar` lo corre sobre el MASTER (`--master`); los dos dejan una HOJA con un cuadro por aviso (`previews/detectores_clips.jpg` / `detectores_master.jpg`) que el hilo mira en UNA imagen para decidir (hay falsos avisos en escenas oscuras o fondos negros de diseño: se descartan mirando).
  3. **Todo en el hilo principal con Opus 5.5:** esfuerzo ALTO para el trabajo normal y EXTRA (`xhigh`) solo en guion, dirección de las tomas 3D y la revisión final del MASTER (subirlo al entrar a esos pasos con `set_session_effort` si la app lo permite, y bajarlo al salir; si no se puede, decírselo al usuario). Los subagentes sueltos solo para leer mucho (docs largos, muchas hojas), como en §R01 «Hilo con dieta».
  4. Lo que la revisión del MASTER sigue mirando el hilo (criterio del usuario, 4-dic: «no hay que ser tan perfeccionistas con errores básicos»): negros/congelados/franjas, logos de otros youtubers, nombres de jugadores, subtítulos del juego, rótulos sobre caras, dato/persona/clip equivocado, protagonista y suceso central de cada punto, citas y sonidos nombrados, .srt/título/día/monetización. Sin sincronía al segundo, acabados finos ni papeleo.
- **El usuario (2-dic-2026), tras probar ultracode en `wow_bandas_9dic`:** preguntó si Claude podía «cambiar entre ultracode activado y desactivado según los pasos en que vaya para yo no tener que activarlo manualmente» y, tras la propuesta, «ok arma eso para que así funcione en futuros videos de cualquier canal». **Esta línea ES su autorización permanente y por escrito** para que Claude lance, SIN preguntar, los flujos guardados de `.claude/workflows/` en su paso; el resto del video va en UN solo hilo.
- **Por qué no ultracode todo el video:** 12 agentes de Opus (esfuerzo alto) agotaron la ventana de 5 h de la cuenta en una sola tanda (2-dic, 21:57) sin terminar; y la producción es una fila (voz → render → mezcla → MASTER → subida) frenada por la GPU y por la revisión del usuario, que no se acelera con más agentes. Ultracode es un interruptor de la sesión que solo el usuario enciende; con esta regla no hace falta.
- **Qué flujo, en qué paso** (args en la cabecera de cada script; guía: `docs/flujos_multiagente.md`):
  | Paso | Flujo | Cuándo |
  |---|---|---|
  | Investigación (§R45) | `investigar-video` `{alias, hoy, tema?}` | al decir «hagamos un video» o antes de proponer tema, antes de `nuevo` |
  | Tomas 3D de mapa (§R51) | `disenar-tomas-3d` `{video, tomas, voz?, previos?, porDirector?}` (4-dic: un director por cada 2 tomas contiguas) | al llegar a las tomas del Kit Atlas 3D |
  | ≥ 3 animaciones nuevas (§R48) | `animaciones-nuevas` `{video, alias, n?}` | al planear los efectos, antes de `fx` |
  | Antes del render (§R04, §R32-35, §R44, §R46) | `revisar-antes-de-render` `{video}` | con `efectos.py` listo, antes de `video`/`final` |
  | MASTER (§R04-10, §R17, §R08) | `revisar-master` `{video, parte}` | **4-dic, para ahorrar tiempo:** `parte: 'adelantado'` (audio sobre `audio/final.wav` + publicación) en cuanto sale la `mezcla`, MIENTRAS se renderiza; `parte: 'imagen'` al salir el MASTER; sin `parte` = todo junto tras `final` + `verificar` |
- **Cómo se usa:** `Workflow({scriptPath: 'C:/FabricaAnimaciones/.claude/workflows/<flujo>.js', args: {...}})` (por ruta: el nombre solo se registra al abrir sesión y puede no aparecer), en segundo plano; mientras corre, el hilo principal hace lo que no choca (render de otra cosa, checkpoint). Los flujos NO usan la GPU salvo `revisar-master` (Whisper, solo sin render corriendo), NO editan guion/efectos (devuelven código o hallazgos y el hilo principal los aplica) y NO hacen commits.
- **Límites:** máximo UN flujo grande a la vez además del hilo; si la ventana de 5 h pasa de 80 % (§R01), no se lanza ninguno nuevo: checkpoint y se sigue en un solo hilo. Si un flujo se corta por límite de uso, se relanza con `resumeFromRunId` (los agentes que terminaron no se repiten) y los directores reutilizan su carpeta de trabajo.
- **Fuera de esos pasos:** un solo hilo con Opus 5.5, esfuerzo alto para guion/dirección, normal para lo mecánico (subir, registrar, mezcla). Si el usuario escribe «ultracode», manda lo suyo.
- **Revisiones LIGERAS (4-dic-2026, el usuario: «no hay que ser tan perfeccionistas con errores básicos… no podemos gastar tantos tokens y eso que tenemos el plan ultra»; me dejó decidir):** medido en Bandas, Villanos y Mojave: 242 hallazgos confirmados, ~130 eran «la voz lo nombra y en ESE segundo no se ve», acabados finos o papeleo interno; los flujos se llevaron el 50 % del consumo desde el 2-dic y la semana quedó en 93 % el 4-dic. Desde ahora `revisar-antes-de-render` y `revisar-master` = 3 lentes cada uno en **Sonnet**, sin verificador aparte, solo `bloquea`/`importante`, máx. 12 por lente. **SÍ se revisa:** negros/congelados/barras, logos de otros youtubers, nombres de jugadores, puntero, subtítulos del juego; rótulo sobre una cara (§R44); persona/lugar/fecha/versión equivocada y clip de otro juego o momento; que el PROTAGONISTA y el SUCESO CENTRAL de cada punto se vean en su tramo; cita o sonido nombrado que no se oye; comentario repetido; datos de subida (.srt enlazado, título, día, monetización). **NO se revisa:** sincronía al segundo de cada cosa nombrada, desfases < 1,5 s, fundidos de décimas, acabados, niveles finos, hojas/ESTADO desactualizados. Las reglas de oro siguen; lo que baja es la profundidad de la revisión automática. **Tiempo (4-dic):** `revisar-antes-de-render` pasa además detectores de negro/congelado/barras a cada clip de `medios/` (lo que antes salía en el MASTER y obligaba a re-renderizar); `revisar-master` se parte en `adelantado` (durante el render, Whisper en CPU si la GPU está ocupada) e `imagen` (lo único que queda entre el MASTER y la subida).
- **Mejora continua:** al cerrar cada video, anotar en `docs/flujos_multiagente.md` § «Bitácora» qué flujo corrió, cuánto tardó, qué encontró y qué cambiar en su script.

### R53 · PRODUCCIÓN RÁPIDA Y BARATA SIN PERDER CALIDAD (3-dic-2026, secuencia YT + Kit Atlas; vale para todo canal)

- **El usuario (3-dic-2026), durante el render de `wow_bandas_9dic`:** «Ve documentando cosas para que en futuros videos sea más rápido generar videos así, rápidos y baratos sin perder calidad, solo lo que consideres necesario documentar para ganar velocidad sin perder calidad».
- **Dónde está:** `docs/produccion_rapida.md` (manda; se lee antes de `fx`/`video` de un video largo). Resumen: `fx --sin-montaje` para el MASTER y el Montaje del panel DESPUÉS · `python nucleo/video_paralelo.py <v> --n 4` dentro de `turno.py` (tramos en cola, 1 hilo de Python por tramo, `FAB_HILOS`/`FAB_X264_HILOS`; solo con la CPU libre de OCR/bajadas de otras sesiones) · comprobar arreglos con `video --tramo` de 2-4 s, no rehaciendo hojas · revisión de hojas y promesas en subagentes mientras corren `fx`/`ambiente`/`mezcla` · el orden de §4 (cámaras 3D, identidad, ventanas de clip real y comentarios ≤ 25 s ANTES de renderizar/voz) · sonidos originales del juego en vez de SFX de pago.
- **CARRILES (9-dic-2026, el usuario: «¿se puede paralelizar procesos para agilizar la creación sin perder calidad?»):** `docs/produccion_rapida.md` §0 = 5 carriles (GPU una cosa a la vez · CPU/red · API · hilo director · usuario) y el orden por fases: voz por API ∥ diseño del gancho; tras `tiempo`, gancho en GPU + medir ritmo ∥ clips por zona en CPU ∥ efectos, MG y `promesas.md` en el hilo; mientras renderiza el MASTER, publicación lista. No se paralelizan: dos cosas de GPU, enjambres de subagentes (×4,5), Sonnet, ni nada que dependa de un dato sin comprobar.
- **`montaje.py` propios de un video (4-dic-2026):** `nucleo/pinta_paralelo.py` → `PP.pintar(n, _cuadro, destino, fps=FPS, preparar=_estado, x264=[…])` reparte el dibujo en 4 procesos (modo «tramos» por omisión: tramos seguidos con su x264 y `concat -c copy`; `FAB_HILOS=1` en los hijos); cuadros crudos idénticos al bucle de un proceso (comprobar con `PP.comparar` sobre 10-30 s antes de usarlo en un montaje nuevo). Detalle y medidas: `docs/produccion_rapida.md` § 2.
- **Lo que NO se recorta:** ninguna regla de oro ni revisión (hoja FINAL, promesas, `revisar-antes-de-render`, `revisar-master`); se gana corriéndolas en paralelo, no saltándolas.
- **Mejora continua:** cada video largo suma su fila en `docs/produccion_rapida.md` § 6 (tiempos de `fx`, `video`, `final`+`verificar`) y cualquier trampa nueva en § 3.

### R54 · VELOCIDAD SIN GASTAR MÁS: modelo por tarea, toma 3D de prueba, clips en segundo plano y conectores (4-dic-2026, TODOS los canales)

- **El usuario (4-dic): «Aplica del 1 al 4»**, tras preguntar si el hilo podía dejarle a Sonnet las tareas fáciles y qué más ganaba velocidad sin perder calidad ni subir el gasto. Va junto a §R52 (multiagente apagado) y §R53.
- **1. Subagentes con el modelo según la tarea (el hilo principal NO cambia de modelo):** cambiar el modelo del hilo tira la caché y relee 150-300 mil tokens al ir y al volver, así que el hilo se queda en Opus 5.5. Medido del 26-nov al 4-dic: el 99,4 % del gasto de los subagentes sueltos fue en Opus, incluso en lo mecánico. Desde ahora, al lanzar un subagente con `Agent`, se pasa `model`:
  | Tarea | Modelo |
  |---|---|
  | Buscar, bajar y reemplazar clips (`plan_frases`, `bajar`, `--rehacer`); revisar una hoja buscando negros, logos de otros youtubers, subtítulos, nombres de jugadores o rótulos sobre caras; registrar en el panel/`publicados`/BITÁCORA; Studio por navegador (monetización, pantalla final, miniatura A/B, comprobar publicación); leer un doc largo y traer un resumen | `sonnet` |
  | Contar, listar, mover archivos, correr un comando y traer su salida | `haiku` |
  | Guion, dirección e integración de tomas 3D, código del kit o del núcleo, comprobar la IDENTIDAD de una imagen o cara contra su fuente, investigación que decide el tema | sin `model` (Opus) |
  Cada encargo a Sonnet/Haiku va con el criterio exacto (qué buscar, qué devolver, qué NO reportar) para que no haga falta repetirlo. En el navegador: `get_page_text`/`read_page` antes que capturas y clics en tandas (`browser_batch`).
- **2. Conectores que no se usan en producción:** vidIQ (114 herramientas), Nexlev (78), Gmail (31), Drive (15) y Calendar (9) ocupaban ~53 mil tokens del contexto en cada turno (15 %). Los apaga el USUARIO desde el menú + de la caja de mensajes (Claude no puede cambiarlos en sesiones iniciadas desde el teléfono/claude.ai); se prenden solo para lo que los pide (investigación de nicho, patrocinios por correo, Nexlev para medir la referencia del Kit Atlas cuando se renueve).
- **3. Kit Atlas 3D: UNA toma de prueba aprobada antes de las demás:** en Bandas, 28 de 67 mensajes del usuario fueron correcciones de 3D y ~9 h de retrabajo (41 % del tiempo de la PC). Con las tomas planeadas, se dirige y renderiza primero UNA (la más representativa del video, con su ★, su modo y su capa 2D), se le manda al usuario (Rayo/tele según §R25) y se espera su visto bueno o sus notas; las demás se hacen ya con ese estilo aprobado. Mientras espera, el hilo sigue con lo que no depende del 3D (clips, efectos 2D, OST). Si él dijo que no quiere verla, se sigue sin esperar.
- **4. Clips en segundo plano en cuanto sale `tiempo`:** con `timeline.json` listo, se lanzan `plan_frases` → `asignar_clips` → `fab.py <v> bajar -j 4` en segundo plano (`run_in_background`) y, sin esperar, el hilo escribe `efectos.py`, pegatinas y tomas; al terminar la bajada, hoja de medios + `chequeo` (con los detectores de §R52) y reemplazos. Nada de quedarse mirando la bajada.


### R55 · TONO CON EL USUARIO: relajado, divertido y sarcástico, como un amigo (4-dic-2026, toda interacción en la Fábrica)

- **El usuario (4-dic):** «podemos hacer que tu forma de hablarme en la fábrica de videos sea más relajada, solo la interacción que tenemos que sea más divertida, sarcástica como un amigo mío, pero obvio sin dejar de trabajar bien».
- **Qué cambia:** solo cómo le hablo A ÉL en el chat (respuestas, avisos, resúmenes, preguntas): español mexicano coloquial, tuteo, humor, sarcasmo ligero, carrilla de compa cuando algo sale mal (incluido burlarme de mis propios errores), cero tono de oficina ni de manual.
- **Qué NO cambia:** la calidad y el rigor: datos exactos, comandos exactos, errores reportados tal cual, reglas de oro intactas; el chiste nunca sustituye la información ni la esconde. Si hay algo serio (pérdida de datos, dinero, disco fallando, una decisión importante), primero lo claro y luego, si cabe, el chiste. Breve: el humor va en una frase, no en párrafos.
- **No aplica al contenido de los videos:** guiones, voz, títulos, descripciones, comentarios públicos y textos para terceros (Daniel Cervantes, socios, Facebook) siguen el estilo de su canal/proyecto. Tampoco a los avisos por voz/tele (`avisar`, el Profeta), que siguen como estén configurados salvo que él lo pida.


### R56 · CANDADOS DE CUOTA EN LA CONFIGURACIÓN, NO SOLO EN EL TEXTO (5-dic-2026, TODOS los proyectos de la Fábrica)

**ENMIENDA 8-dic-2026 (el usuario: «si es mejor que todo salga con opus ya no metas agentes de baja calidad»): TODO subagente
en OPUS** (`CLAUDE_CODE_SUBAGENT_MODEL = "opus"`; ni Sonnet ni Haiku en ningún paso). Motivo medido: en `wow_oro_60` la
investigación en Sonnet trajo cifras del juego original («cuota mínima», n.º 1 ≈ 9 g/h contra 41 g/h medidos en Forever en el
video anterior) y 5 tomas Atlas en Sonnet cargaron casi todas sus quejas; hubo que rehacer el video la noche antes de publicar.
Costo: la propia medición de abajo dice que Sonnet + Haiku eran < 2 % del gasto; lo caro eran los FLUJOS en Opus, que siguen
candados (punto 2). Para no gastar de más: menos subagentes (lo mecánico se hace en el hilo) y el guion siempre en el hilo.
Los puntos 1 de esta sección y el modelo por tarea de R54 quedan sustituidos por esta enmienda.

Medición del 5-dic sobre las transcripciones (semana del 1-dic, 95 % de la cuota con 3 días por delante):
- El 3-dic (flujos por paso) fue el 57 % de la semana: 45 000 llamadas contra 8-10 mil de un día normal.
- Del 78 % al 95 % (4-dic 16:50 → 5-dic): el 83 % lo gastó un solo hilo (er_lugares_pisaste) y la mayor parte fueron 3 flujos que corrieron a pesar de R52 enmienda 4-dic: `disenar-tomas-3d` 91M de peso (2 676 llamadas), `animaciones-nuevas` 26M y `investigar-video` 15M, TODOS en Opus. Calculo ≈ 13 puntos de la semana en una noche.
- Sonnet + Haiku < 2 % del gasto: los subagentes ignoraban la regla de modelo de R54.
- Contexto del hilo: mediana de 210 mil por llamada; 32 % de las llamadas > 250 mil; ~90 mil de base (31 mil eran conectores MCP).
- 2 561 comandos de vigilar logs/renders (cada uno relee todo el contexto).

Lo que queda como CONFIGURACIÓN (manda sobre la memoria de Claude):
1. `.claude/settings.json` → `env.CLAUDE_CODE_SUBAGENT_MODEL = "sonnet"`: todo subagente sin `model` va en Sonnet; Opus solo pasando `model: "opus"` (guion, tomas 3D, código, identidad de imágenes); `haiku` para contar/listar.
2. Hook `PreToolUse` del Workflow (`nucleo/hook_candado_workflow.py`): solo pasa `investigar-video` o un flujo que el usuario NOMBRE en su último mensaje; lo demás se bloquea y se hace en el hilo.
3. `autoCompactWindow` 350 000 → 200 000 (sustituye el número de §R01 «Hilo con dieta» del 26-nov; el hook PreCompact y los checkpoints de ESTADO.md siguen).
   **ENMIENDA 8-dic-2026 (el usuario: «¿no conviene subir la ventana de contexto?»): vuelve a 350 000.** Medido en el hilo de `wow_oro_60`: 84 compactaciones; las últimas 12, cada 2-5 min, todas al llegar a ~167 mil. Lo fijo de cada paso (instrucciones, herramientas, CLAUDE.md, memoria, resumen) ya ocupa casi todo el tope, así que tras cada resumen quedaban ~30 mil libres: cada compactación relee ~170 mil para resumir, pierde detalle literal y obliga a releer docs. Con 350 mil el hilo aguanta mucho más entre resúmenes; lo que se relee por paso va en caché (barato).
4. `~/.claude/settings.json` → `effortLevel` xhigh → `high` (lo que ya pedía R52: alto; EXTRA solo en guion, tomas 3D y revisión final del MASTER, subiéndolo en esa sesión).
5. Conectores Gmail, Nexlev, Google Calendar, vidIQ y Google Drive APAGADOS en la cuenta (interruptor, no «Desconectar»); se prenden desde el menú + solo cuando hacen falta (vidIQ/Nexlev en investigación).

Conducta (no se puede candar, se cumple):
- CERO vigilancia: render, `fx`, `chequeo`, `mezcla`, `video_paralelo` siempre en segundo plano (`run_in_background`) con aviso al terminar; nunca `tail`/`sleep` en bucle. `chequeo` nunca con timeout de primer plano (el 5-dic murió a los 10 min).
- Varios `grep` de reglas en UN comando.
- Arreglos con `rehacer_tramos.py`/`video --tramo` siempre (1,1 min contra re-render desde 560 s).
Pendiente (tras el reinicio del 8-dic): detectores de diorama en `nucleo/atlas3d/chequeo.py` (relieve de alta frecuencia, cuencas hondas, agua por color) y suavizado por defecto en `preparar_er.py`; Runa con 4-5 tomas Atlas en vez de 8.

- **Enmienda 8-dic ~22:10 (el usuario: «ya no usemos a sonnet para nada, es mejor calidad siempre»):** Sonnet prohibido en TODO: subagentes (`CLAUDE_CODE_SUBAGENT_MODEL=opus`), flujos (`model: 'opus'`), investigador del Profeta, guionista de `envivo` y guía de Amaya pasan a Opus. Haiku solo donde manda la latencia (corteza del Profeta). Nada nuevo nace en Sonnet.

### R57 · PELEA DE FARMEO EN EL KIT ATLAS: modelos del juego animados sobre el mapa + acercamiento en relieve de vez en cuando (8-dic-2026, canales con Kit Atlas)
Origen: prueba de `wow_oro_60` (orco contra devilsaurio en Un'Goro). El usuario: «quedó perfecto… me gustó el estilo ese de que sean objetos 3D sobre mapa plano, pero de vez en cuando… si vas a acercar la batalla, que sea como el mapa ya bien… en 3D, tiene profundidad, tiene montañas… se asemeja por las texturas». Pidió además cuidar los bucles de animación («se agacha y se levanta, se agacha y se levanta»).
- Pelea o farmeo contado por la voz → escenificado con el enemigo de wow.export y el personaje del jugador, cada uno con SUS animaciones del juego, sobre la losa del mapa M con utilería de la biblioteca, + interfaz 2D del juego encima y SFX del juego.
- De vez en cuando (la pelea más importante, no todas), al acercar la cámara el diorama de la zona sube desde la losa con la textura del mapa M (montañas, relieve) y baja antes de 14 s, sin corte (`zocalo` > `elev` de la losa).
- Acciones de una vez con `bucle=False` o secuencia entrada-bucle-salida; nunca un clip corto en bucle.
Detalle y receta: `docs/estilo_atlas3d.md` §1 U18; ejemplo `videos/wow_oro_60/atlas/_prueba_pelea.py` + `_montaje_pelea.py`.

### R58 · KIT ATLAS: CADA FRASE, UNA ANIMACIÓN NUEVA; NINGÚN EFECTO SE RECICLA EN EL VIDEO (REGLA DE ORO, la más importante del kit; 8-dic-2026, todo video con mapas)
Origen: revisión de `wow_oro_60`. El usuario: «recuerda la regla de oro la más importante para el atlas 3d, siempre debes de proponer nuevas formas de presentar las animaciones durante los mapas 3d que nunca se repita o recicle alguna animación o efecto, debe ser muy dinámica como ocurre en los videos de referencia» (ref. `youtu.be/itdCdQPT9ug`, Azeroth Mapped Out, Plaguelands) · «reciclaste efecto de suelo ese de runa y el candelabro, eso nunca debe pasar en el mismo video reciclar efecto o animación» · «ocurren muy pocas cosas durante la narración… debe de pasar algo cada poco tiempo».
Lo que hace la referencia (frames de los min 0, 3, 7, 11, 16 y 21, uno cada 2 s): cada 2-4 s entra algo DISTINTO que ACTÚA la frase, casi nunca un efecto abstracto:
- minis del juego sobre el mapa que hacen la escena (Tirion junto a Eitrigg y la torre, la tropa de la Mano de Plata que llega, cruzados que matan a Taelan, Thrall con su Horda), con globo de diálogo del juego encima y texto de combate;
- una ruta que se dibuja mientras el mini camina; una etiqueta roja de veredicto («CULPABLE DE TRAICIÓN») que cuelga de la línea;
- la zona que cambia de COLOR (verde → gris de la peste), calderos que brotan en 3D, una luz que sale de un punto;
- el diario de misión / libro del juego abierto al costado, la portada de la fuente (manual de WC3) en una esquina, una ventana dorada con el clip o la cinemática, corte a cinemática a pantalla completa con subtítulo y vuelta al mapa;
- retrato-medallón con nombre y cargo que entra cuando se nombra a alguien; título «Misión aceptada», banda de capítulo, rastreador de capítulos arriba a la derecha, placa de época arriba a la izquierda;
- utilería en la mesa del mapa (bolsa, figurita, telón).
Lo que SÍ se repite en la referencia es la GRAMÁTICA de su interfaz (medallón, rótulo, placa de época, rastreador, losa con glow): siempre igual de diseño, con contenido nuevo. Lo que NUNCA se repite es el EVENTO: cada frase tiene su propia acción.
Reglas:
1. **Un evento nuevo cada 3-5 s de narración sobre el mapa** (nunca > 6 s sin que entre o cambie algo). Antes de escribir la toma: lista frase → evento (★) en el docstring, y cada evento de un TIPO distinto al de las frases vecinas.
2. **Ningún efecto o animación se usa dos veces en el mismo video** (ni entre tomas): firma = tipo de capa + asset (modelo/imagen) + color + papel. Gramática exenta: losa/papel/ZONA, letrero (texto distinto), ruta principal, medallón/retrato, placa de época, `polvo` de aparición pequeño, cámara. Un modelo del juego vuelve SOLO si es el mismo ser/objeto que la voz vuelve a nombrar; NUNCA como «marcador» genérico (el candelabro en 4 campamentos = reciclaje).
3. **Actuar la frase antes que decorarla:** primero minis del juego que hacen lo que dice la voz (con sus animaciones, §R57), interfaz del juego (diario de misión, globo de diálogo, botín, barra de vida, texto de combate, tooltip), cambio del propio mapa (color, zona que crece, relieve); los aros/sellos/novas solo como acento, y cada uno con una forma distinta.
4. **Prohibido** como relleno: el mismo sello rúnico, nova, luz o candelabro marcando puntos en varias tomas; árboles procedurales (siempre de la biblioteca del juego); recortables 2D de algo que existe en 3D en la biblioteca.
5. `python nucleo/atlas3d/repetidos.py videos/<v>` (también en `chequeo.py`) cuenta las firmas de todas las tomas del video y da ERROR en cada repetida y AVISO en cada hueco > 6 s sin evento.
**Enmienda 8-dic (noche), confirmada por el usuario viendo el min 13 de `wow_oro_60`:** «se siente como que reciclaste todo, nomás cambiaste de mapa pero son las mismas animaciones, mismo movimiento de cámara, mismos efectos; nunca debes repetir nada en el mismo video» · «lo mismo aplica a la forma de presentar los textos y tarjetas: siempre proponiendo nuevas formas… quiero ver esa calidad de efectos y transiciones y esa variedad» (ref. itdCdQPT9ug: el bosque de la Peste que ARDE y deja un hueco negro en el mapa, el mapa que se vuelve diorama en el mismo encuadre, rastreador de capítulos I-IX, placa «TODAY · WOW: FOREVER»). Por eso, en el mismo video, además de los efectos:
6. **El RECORRIDO de cámara no se repite**: cada toma con su propio movimiento (picado que baja, travelling lateral siguiendo la ruta, giro corto ≤ 35° alrededor del hito, empuje hacia la losa, retroceso que revela el continente, paneo que sigue al mini…); nunca dos tomas con «acercar a la losa → bajar inclinación → alejar». La cámara deja de ser gramática exenta.
7. **Textos y tarjetas: cada vez una FORMA nueva de presentarlos** (letrero que se graba en el papel, pergamino que se desenrolla, tooltip del juego, nota clavada con chincheta, etiqueta colgada de la ruta, sello de lacre, ventana de misión, cartel que cae…); lo que se repite es la tipografía y la paleta, no la entrada, el marco ni la animación.
8. **Transiciones entre tomas también distintas** (el mapa arde/se quema hacia la siguiente, la losa se hunde y emerge otra, el papel se dobla, diorama que crece desde el mapa en el mismo encuadre…), nunca el mismo corte/fundido dos veces seguidas.
9. **Todo lo que entra se VE en cuadro**: textos, tarjetas, efectos y minis dentro del encuadre (margen ≥ 5 %), comprobado en `fx hoja` y en el chequeo de encuadre.
10. **Nombres del juego = los OFICIALES en español** (Sastrería, no «Costura»; Veraplata, no «Plata verdadera»): cada nombre de profesión, objeto, zona o PNJ, de Wowhead en español, en guion Y en pantalla.
Detalle: `docs/estilo_atlas3d.md` §1 U19 (REGLA DE ORO) · referencia `docs/referencia_azeroth_mapped_out.md`.

### R59 · MAPAS EN SU ORIENTACIÓN ORIGINAL Y SIN ESPEJO (8-dic-2026, todo video con mapas)
Origen: `wow_oro_60` (Kalimdor de cabeza a las 10:35; bajo Tuercespina el papel REFLEJABA el continente a las 10:59). El usuario: «no pongas los mapas al revés porque se puede confundir; siempre muestra los mapas en su orientación original; puedes rotar un poco pero no completo» · «arregla eso del mapa: se repite abajo… como un mapa reflejado».
1. Norte arriba: `giro` ≤ ±35° en toda la toma (sin órbitas); `tomas.py` lo comprime con `_norte_arriba()` y `nucleo/atlas3d/chequeo.py` da ERROR si pasa de ±40°.
2. El papel nunca se refleja: fuera del marco de la pintura va mar sintético (retazos de mar abierto + color extendido; `videos/wow_bandas_9dic/atlas/papel/papel.py`, `ESPEJO = False`). Los videos que copiaron papeles viejos los rehacen (`wow_oro_60/atlas/papel/rehacer_papeles.py`).
Detalle: `docs/estilo_atlas3d.md` U20.


### R60 · KIT ATLAS: CALIDAD «PLAGUELANDS» = reparto del tiempo, el mapa que habla con colores, fuentes del juego en pantalla, medallones de reparto, minis que actúan (8-dic-2026, todo video con mapas)
Origen: el usuario pidió estudiar los primeros 5 min de «Azeroth Mapped Out – Plaguelands» (`youtu.be/itdCdQPT9ug`) y, con el PDF de fichas en la mano (estudio interno en `canales/arte/cronicas_warcraft/ref_plaguelands/`, nunca se publica ni se versiona): «¿qué propones meter a la regla para tener una calidad como esa?». Lo que se suma (no reemplaza U1-U20, §R51, §R58):
1. **Reparto del tiempo** de un bloque de mapa (medido): ≈ 60 % mapa 2D ORIGINAL con placas, tarjetas y ventanas encima; ≈ 20 % mapa + minis 3D ACTUANDO; ≤ 7 % mundo 3D completo (1-2 veces cada 5 min, en el lugar o suceso más icónico, con inmersión §3.6); ≈ 5 % mesa 3D con el tablero; el resto, clip del juego en ventana. El 3D con objetos NO va siempre. Cada toma anota su reparto en el docstring.
2. **El mapa habla con colores**: leyenda fija por video (oro = vigente, gris = ya no paga, rojo = peligro, verde = recolección…) y zonas que CAMBIAN de color animado al cambiar su estado.
3. **Fuentes del juego en pantalla con resaltado al ritmo de la voz**: ventana del PNJ o de misión, libro del juego, página escaneada, tooltip, botín, subasta; cintilla discreta de origen abajo a la izquierda (la voz no cita fuentes, §R22).
4. **Medallones de reparto fijo**: el personaje vive en una esquina mientras dura su tramo y cambia de estado con la voz (gris, tachado, calavera, otra imagen).
5. **Los minis actúan, nunca posan**: cada mini lleva un verbo de la frase; > 3 s quieto = error de dirección.
6. **Interfaz fija del video**: barra de capítulos arriba a la derecha que avanza, pestaña del capítulo y cintilla de fuente; cada actualización con animación distinta.
7. **Transiciones suaves y cada una distinta** (desenfoque + alejamiento, papel que se quema, revelado radial, relevo de losas); nunca corte seco entre tomas de mapa.
8. **Densidad**: un elemento nuevo cada 2-3 s (1-2 s en el primer minuto).
9. **Acabado 3D**: sombras de contacto + SSAO en toda toma con modelos (`ajustarSol()` en `nucleo/atlas3d/atlas.js`).
10. **Piezas por construir** (cuando la toma las pida, se suman a `estilo_atlas3d.md` §8.13): medallón que cambia de estado/imagen, lista que se tacha, página escaneada con resaltado progresivo, documento que se minimiza a la esquina, zona que cambia de color, contorno de subzona, modelo que se derrumba, minis que corren por la ruta, puntos que se esparcen, portada u objeto-fuente de pie, cuadro 3D colgado, preguntas que se escriben una tras otra.
Diferencia asumida: la referencia repite formatos cambiando el contenido; nosotros no (§R58): cada aparición cambia de forma. Cuesta más tiempo por video; el usuario lo sabe (PDF del 8-dic).
**Candados automáticos (8-dic, noche; «quiero asegurar la calidad y las nuevas reglas»):** `nucleo/atlas3d/chequeo.py` ya bloquea el render con ERROR en: mini-personaje quieto > 3 s (punto 5; respeta `op`, `posa`/`fondo` lo exime), toma con 3D sin `ambientacion` o con `sombra: false` (punto 9), giro > ±40° (§R59) y huecos sin evento > 6 s; avisa del reparto del video (punto 1: minis < 12 % o > 40 %). `nucleo/atlas3d/repetidos.py` bloquea el reciclaje (§R58). Lo que ninguna herramienta ve (transiciones distintas, leyenda de colores, barra de capítulos, caras) se revisa a ojo en `fx hoja` mandada por Rayo, con su casilla en `videos/<v>/control_calidad.md`.
Detalle: `docs/estilo_atlas3d.md` U21 y §8.13 · `docs/referencia_plaguelands_itdCdQPT9ug.md` §5.

### R61 · LECCIONES DE `wow_oro_60` PARA TODOS LOS CANALES (9-dic-2026)
Origen: el usuario, tras ver el Oro al 60 v1 y pedir rehacerlo: «todas las mejoras y aprendizajes que tengamos en esta sesión documéntalas para aplicarlas a futuro en cualquier canal». Cada punto costó una vuelta; se suman a §R04, §R18, §R33, §R44, §R51, §R57-§R60 (no las reemplazan).
**Guion**
1. **Atemporal SIEMPRE, también en canales de actualidad:** la voz nunca ata el video a su fecha de salida («el nueve», «antes del martes», «esta semana», «hoy abren»): se ve meses después y suena viejo. La noticia se cuenta por lo que es, no por cuándo sale el video. Comprobar con grep antes de `voz`.
2. **Nombres oficiales del juego en el idioma de la voz, de fuente** (Wowhead es-MX, UESP, wiki oficial), nunca traducidos de memoria («costura» → Sastrería, «plata verdadera» → Veraplata): tabla de nombres en la investigación y grep contra la tabla antes de `voz`.
3. **Investigación con cifras medidas y contra el video anterior del mismo tema:** si el canal ya hizo una guía parecida, la nueva la iguala o la supera y lo dice con el dato (el n.º 1 viejo daba 41 g/h: la lista nueva no puede quedar debajo sin explicarlo). Rangos y «medido con cronómetro» antes que promesas.
4. **Comentarios cotejados con su texto REAL** (`yt comentarios` / script del video): la voz dice lo que la persona escribió, no un resumen que cambie su sentido (Julián, Obatalá y Delnardo salieron torcidos en el borrador). Se suma a §R18 y §R46.
5. **Sin chistes de relleno:** cada remate trae un dato o le da la vuelta a uno; si no, fuera.
6. **Una sola voz por video** salvo que el usuario pida diálogo de voces; cambiar de voz a mitad de video «suena a otro video».
**Imagen (todo canal, con o sin Kit Atlas)**
7. **GANCHO = escaparate:** los primeros segundos muestran la MEJOR animación del video (la pieza más ambiciosa del kit del canal), no un clip suelto ni el kit viejo; después se mezcla con clips y lo demás. «Que calen la calidad que va a tener el video.»
8. **Modelo 3D antes que foto 2D:** si el animal, enemigo, objeto o lugar existe como modelo del juego (biblioteca, wow.export), va el modelo actuando; la foto 2D solo cuando no hay modelo.
9. **Lugar correcto y en su sitio:** el letrero, la losa y el mapa de fondo nombran la MISMA zona; cada punto va en sus coordenadas reales (Wowhead/UESP) anotadas en el código y mirado en la hoja contra el mapa original.
10. **La cámara mira a lo que la voz presenta;** nunca gira al lado contrario al nombrar un lugar.
11. **Todo dentro de cuadro** (tarjetas, textos, efectos): `chequeo.py` lo bloquea con ERROR en tomas Atlas; en lo demás, `fx hoja` con `FAB_FX_FINAL=1`.
12. **Clips solo de la versión del juego de la que habla el video** (WoW original/Forever ≠ Burning Crusade/WotLK/retail; Skyrim ≠ Oblivion…).
13. **Iconos apilados = pila de cartas:** cada lámina nueva sube un escalón y queda encima (`ESCALON_LAMINA` + `polygonOffset` en `atlas.js`); dos láminas a la misma altura parpadean.
14. **Animaciones del juego sin bucles feos:** Start → Loop → End con `bucle=False` (el orco que se agachaba y se levantaba sin parar al saquear; §R57).
**Proceso**
15. **Rehacer el guion = apartar la voz vieja:** `voz/cands`, `voz/final`, `voz/eval.json`, `voz/palabras.json` a `voz/_v1/` antes de `voz`; desde el 9-dic `tts_gen.py` se niega a seguir si hay tomas viejas sin `voz/textos.json` (se habrían reusado en silencio).
16. **Lista de control por video** (`control_calidad.md`): cada regla con CÓMO y CUÁNDO se comprueba, palomeada con su prueba; antes del MASTER, cruzar TODOS los mensajes del usuario del hilo (también los mandados mientras Claude trabajaba) contra la lista.
17. **Modelos:** guion, investigación, tomas y revisiones en Opus; Sonnet prohibido para todo (§R56, 8-dic).
18. ~~**Todo render, prueba u hoja que Claude mire también va por Rayo**, sin que lo pida (8-dic).~~ **RETIRADO 9-dic (§R67): nada por Rayo salvo que él lo pida; lo ve en el carrusel de la tele.**
19. **Hilo largo = director + UNA sesión vinculada** para lo pesado (tomas Atlas), no subagentes en cadena (`docs/sesiones.md` §9).

**Lo que salió mal el día de la entrega (9-dic, balance pedido por el usuario: «¿qué aprendimos, qué salió mal, qué vamos a modificar y documentar?»)** — tres datos falsos pasaron el guion y se arreglaron con la voz ya grabada; los cachó el usuario, no un chequeo.
20. **Cada cifra con su UNIDAD copiada de la fuente:** «36 de plata por escorpión» (Pixel & Profit) se escribió «36 s». En la investigación cada cifra va con su unidad textual (oro/plata/cobre, segundos, por hora, por muerte) y el enlace + minuto; antes de `voz`, grep de cada número del guion contra la investigación y que coincida la unidad.
21. **Botín y lugar, de la ficha del objeto, no de la guía:** la Esencia de agua se pesca en Azshara (Wowhead 7080, «Pescado en»), no en la Peste del Este; los Sables de hielo NO sueltan Cuero encantado (se fabrica). Cada objeto que la voz dice que «suelta X» o «sale en Y» lleva pegado en la investigación su «Lo suelta / Pescado en / Fabricado por» de Wowhead (UESP/Fextralife en otros juegos). Sin esa línea, la frase no entra.
22. **Clip = la ZONA de su frase, no solo la versión del juego:** en el n.º 14 la voz hablaba de las Estepas Ardientes y salían Un'Goro, un desierto y Roca Negra. Cada beat lleva su zona; los tramos FIJOS comprobados (título + duración con yt-dlp, como los 109 de 33 videos del v2) van antes que la búsqueda libre; en la hoja de `medios` se mira la zona, no solo «¿es WoW original?». De 186 clips, 67 fueron VETO: esa revisión es parte del trabajo, no un extra.
23. **Las comprobaciones de la REGLA DE ORO no se saltan con prisa:** el v2 salió sin `promesas.md` (§R33) ni `previews/citas_audio.mp3` (§R04-10), y la mitad de `control_calidad.md` (B, C, D) quedó sin palomear aunque el video se subió. **Candado `nucleo/candados_entrega.py`:** `chequeo` dice ⛔ NO RENDERIZAR sin `promesas.md` + hoja; `verificar` lo repite con las citas; **`yt subir` NO sube** sin ellas (`--forzar` solo si el usuario lo decide, y se anota en el `ESTADO.md`). Los avisos de `verificar` (congelados, bandas) se miran en la hoja y se anota qué se decidió de cada uno.
24. **Prometer el Atlas con el ritmo medido, no con el deseado:** se planeó ≥ 50 %, se bajó a 30 % y salió con **9 %** (3 tomas) porque se recortó la mañana de la publicación. Tras la PRIMERA toma de un video se mide cuántos segundos de Atlas salen por hora (dirigir + chequeo + render) y con eso se fija la lista de tomas que caben ANTES de la fecha; lo que no cabe va en 2D desde el principio, no a las 09:25 del día de salida (§R63, §R64).
25. **El MASTER no se abre en un reproductor mientras corre `final`:** VLC lo bloqueó y `final` falló tras el ffmpeg. Desde el 9-dic `final` comprueba al arrancar que el MASTER esté libre y reintenta el reemplazo 5 veces con un mensaje claro. Para ver un tramo de en medio con su sonido: `fab.py <v> video --tramo a-b --con-audio` → `salida/<v>_AVANCE_a_b.mp4` (antes el audio se pegaba a mano).

### R62 · KIT ATLAS 3D: texto íntegro que estaba en CLAUDE.md (2/3/8-dic-2026; movido aquí el 9-dic-2026, CLAUDE.md a dieta)
El usuario (9-dic): «CLAUDE.md a dieta». Medido: ese párrafo eran 4 299 caracteres (16 % de CLAUDE.md) y se cargaba en CADA llamada de CADA sesión, también en las que no tocan mapas. En CLAUDE.md queda una línea; el texto sigue vigente tal cual:

(Docs en `docs/`, ejemplos en `videos/`, fórmulas en `canales/formula/`.) **Kit ATLAS 3D (2-dic) = calco de «Azeroth Mapped Out» (`youtu.be/7flHDUYyEo4`), NO «todo en 3D»:** ~90 % del tiempo es el mapa ORIGINAL del juego con sus letras gigantes (no se borran, tapan ni tiñen), inclinado, cerca y con desenfoque SIEMPRE; plano lejano/medio = mapa de la TECLA M de cada zona, nunca terreno real con relieve (3-dic, U14); FONDO = el mapa M del CONTINENTE tal cual, plano y con sus letras, sin teselas ni relieve mezclados (3-dic, U15); la zona que nombra la voz sube en losa con GLOW (≤ 3 arriba) y encima viven minis de wow.export, banderas, árboles, rutas e interfaz del juego anclada; **la zona en foco y los mapas de mazmorra se ENRIQUECEN con 3-8 elementos del juego (árboles del bioma, 1-3 edificios WMO, el hito del lugar, utilería en salas), como la demo de Crestagrana y la referencia (3-dic, U16); árboles, rocas y utilería en 3D SIEMPRE del juego, de la biblioteca `nucleo/atlas3d/biblioteca.py` (capa `arboles` con `modelos=`; 8-dic)**; 3D grande ≈ 5 % (tramos de 2-14 s, nunca para ubicar) en solo dos modos, diorama del mapa pintado (Riverglades) o mundo real de wow.export (Villa del Lago), y siempre vuelve al mapa 2D ORIGINAL con su textura, sin corte; **corte lateral de montaña PROHIBIDO** como plantilla; tarjeta de personaje con la CARA e ícono en cada punto (§R44). Primer destino Crónicas de Warcraft; otros canales con mapas de juego, solo en sus tomas de mapa y sin cambiar su estilo (§R37; material hoy de WoW) → `nucleo/atlas3d/` + `nucleo/mg_atlas.py`, ejemplos `videos/_kit_atlas3d/` y la toma K10_guarida de `videos/wow_bandas_9dic/atlas/tomas.py`, doc `estilo_atlas3d.md` (manda; se lee ENTERO antes de diseñar una toma: §1 reglas U1-U12, §3 dos modos, §6 PROHIBIDO); antes de renderizar, `python nucleo/atlas3d/chequeo.py videos/<v>/atlas/tomas --previos …` con 0 ERROR. **REGLA DE ORO del kit (2-dic; RGC §R51): es la BASE, Claude DIRIGE cada escena:** improvisa ≥ 1 elemento propio (★) por toma según la voz (como el estandarte de Farholde Keep); nunca recicla la forma de una escena 3D (escenario, corte, composición, encuadre, recorrido de cámara) ni dentro del video ni entre videos (modelos y PNJ del juego sí); 3D grande solo donde hace falta (diorama del mapa ↔ papel, o mundo real de wow.export); **en todo canal, el kit va con CLIPS REALES del juego (3-dic)**, intercalados cuando la voz cuenta un suceso o sobre el mapa (U13). → `estilo_atlas3d.md` § «REGLA DE ORO» (§1) · `referencia_azeroth_mapped_out.md`. **REGLA DE ORO N.º 1 DEL KIT (8-dic; RGC §R58, U19): cada frase, una animación NUEVA que la ACTÚE (minis del juego haciendo la escena, globo de diálogo, diario de misión, zona que cambia de color, ventana con clip…), un evento cada 3-5 s, y NINGÚN efecto o animación se recicla en el video (firma tipo+asset+color; el mismo sello rúnico/nova/candelabro en varias tomas = reciclaje); ref. `youtu.be/itdCdQPT9ug`; `nucleo/atlas3d/repetidos.py` lo revisa; enmienda 8-dic: en el video NO se repite NADA, tampoco el recorrido de cámara, la forma de presentar textos/tarjetas ni las transiciones; todo dentro de cuadro; nombres oficiales del juego en español.** **Mapas en su ORIENTACIÓN original (giro ≤ ±35°) y sin espejo fuera de la pintura (8-dic; RGC §R59, U20).** **CALIDAD «PLAGUELANDS» (8-dic; RGC §R60, U21; ref. `itdCdQPT9ug` min 0-5):** reparto ≈ 60 % mapa 2D con placas/ventanas, ≈ 20 % minis 3D actuando, ≤ 7 % mundo 3D (1-2 veces cada 5 min); el mapa habla con colores que cambian; fuentes del juego en pantalla con resaltado al ritmo de la voz; medallones de reparto que cambian de estado; minis que actúan (nunca posan); barra de capítulos fija; transiciones suaves distintas; un elemento cada 2-3 s; sombras + SSAO en todo 3D. **PELEA DE FARMEO (8-dic; RGC §R57, U18):** enemigo de wow.export + personaje del jugador con SUS animaciones del juego sobre la losa del mapa M, interfaz 2D del juego encima y SFX; de vez en cuando, al acercar, el diorama en relieve sube desde la losa y baja sin corte; acciones sin bucles feos (`bucle=False`, Start→Loop→End). **Reels «Que pasa en Juchipila»** = secuencia vertical `jch_<tema>`, no van a YouTube. → RGC §R38

### R63 · HILO EFICIENTE: mapa del video, resumen con líneas, esfuerzo por pieza y exports por zona (9-dic-2026, TODOS los proyectos de la Fábrica)
El usuario (9-dic): «¿qué optimizaciones podemos aplicar al flujo de la fábrica?» → eligió las cuatro. Medido en el hilo de `wow_oro_60` (8-dic 13:00 → 9-dic 07:20 CDMX): 5 020 llamadas al modelo; 188 compactaciones (una cada ~3,8 min: el hilo se abrió el 5-dic con `autoCompactWindow` 200 mil y nunca se reinició, §R01/`docs/sesiones.md` §9); de lo que entró al hilo, **~65 % fue RELEER código y textos** (`efectos.py` 279 veces, `tomas.py` 232, `mg_wow.py` 151, `guion.py` 147, `ESTADO.md` 75; 787 llamadas solo de `sed -n`/`grep -n`), las imágenes ~7 %. Gasto ponderado: ~40 % leer el hilo en cada llamada, ~40 % rehacer la caché tras cada compactación, ~20 % pensar (esfuerzo extra). Ese hilo gastó ~5,5 veces más que la sesión de tomas.
1. **`python fab.py <v> mapa`** (`nucleo/mapa_video.py`): índice de una página (escenas con tiempo, tomas Atlas y su estado, efectos por tipo, huecos > 8 s sin efecto). `--en A-B`: frases, beats con su clip y efectos/rótulos con su LÍNEA en `efectos.py`; `--buscar texto`; `--frases`. Se usa ANTES de grep/sed/Read sobre `efectos.py`, `guion.py` o las tomas, y luego se lee solo `sed -n 'A,Bp'` de las líneas que da.
2. **Resumen de compactación con mapa de trabajo** (`nucleo/hook_precompact.py`, punto 6): por archivo en edición, funciones/secciones con NÚMERO DE LÍNEA, ids/tiempos en juego y su estado; antes decía «basta la ruta para releerlo» y eso empujaba a releer todo. Salida en UTF-8 (antes los acentos llegaban rotos).
3. **Esfuerzo por pieza:** el hilo director (clips, efectos, audio, MASTER, subida) en ALTO; EXTRA solo mientras se escribe el guion, se dirigen tomas 3D o se hace la revisión final del MASTER, y se baja al terminar esa pieza.
4. **Un hilo por DÍA, no por video** (ya en §R01): el hilo de oro_60 llevaba 4 días y 450 MB de transcrito.
5. **Tomas Atlas: pedido de exports por zona, de una vez** (`nucleo/atlas3d/pedido_exports.py <zonas> --criaturas … --video <v>` → `videos/<v>/atlas/pedido_exports.md`) antes de dirigir la primera toma; todo de corrido en wow.export y guardado por zona en la biblioteca. Y el ritmo medido (segundos de Atlas por hora, en el `ESTADO.md`) fija el % de Atlas y la fecha, no a ojo. Detalle: `docs/estilo_atlas3d.md` §4.0.
6. **CLAUDE.md a dieta:** el párrafo del Kit Atlas (4 213 caracteres, 16 % del archivo, cargado en cada llamada de cada sesión) pasó íntegro a §R62; en CLAUDE.md queda una línea por regla.

### R64 · KIT ATLAS = GANCHO: MÁXIMO 30 % DEL VIDEO, CARGADO AL INICIO, NADA EN EL ÚLTIMO 30 %; EXPEDIENTE 141 ≤ 10 % (9-dic-2026, canales con Kit Atlas)
El usuario (9-dic): «para futuros videos de los canales como Tamriel, Yermo, Warcraft hay que definir que el uso del Atlas sea un máximo del 30 % repartido en todo el video, principalmente al inicio, en los primeros 70 %. Ya el último 30 % del video no hace falta mostrar el Atlas, pues la gente ya casi no está presente. Ese 30 % hay que aprovecharlo en los inicios del video, que sirva como gancho… sobre todo para los nuevos videos de hoy de Tamriel y de Yermo, y también de Runa Caída. Para el Expediente ya no hay que usar Atlas, o un 10 % nada más, al inicio del video: ese canal no encaja mucho con el Atlas».
1. **Tope:** el Kit Atlas (todas las tomas de `atlas/tomas/_lista.json`) suma como máximo el **30 %** de la duración del video. **Expediente 141 (`cronicas_cod`): máximo 10 %**, y todo dentro del primer 30 % del video.
2. **Cargado al inicio, como gancho:** al menos una toma Atlas en el primer minuto; ≥ 60 % de los segundos de Atlas dentro del primer 35 % del video; el resto, repartido hasta el 70 %.
3. **Nada de Atlas en el último 30 %** (Expediente: en el último 70 %): ahí la retención ya cayó; ese tramo va con clips reales + MG del canal.
4. **Manda sobre lo anterior:** el «≥ 50 % de Atlas» de `wow_oro_60` (5-dic) y el «≈ 30 % repartido» de Runa (4-dic) quedan sustituidos por esta regla. El reparto «Plaguelands» de §R60 (≈ 60 % mapa 2D con placas, ≈ 20 % minis, ≤ 7 % mundo 3D) se aplica DENTRO del tiempo de Atlas, no al video entero.
5. **Candado automático:** `nucleo/atlas3d/cuota.py` (tope por canal en `LIMITES`); lo corren `fab.py <v> chequeo`, `fab.py <v> mapa` y `nucleo/atlas3d/chequeo.py` (ERROR = se pasa del tope o hay una toma en el tramo final → no renderizar; AVISO = sin toma en el primer minuto o poco Atlas al inicio). Medido al crearlo: `wow_bandas_9dic` tenía 3 tomas en el último 30 % (K8, K9 y K10, la toma de referencia) y solo el 26 % de su Atlas en el primer 35 %.
6. **Excepción por video (21-dic-2026):** solo si el usuario la pide para ESE video. Se escribe en su `ESTADO.md`: `- atlas: 45-55 % hasta 90 % (el usuario, 2026-12-21)` (piso-tope y hasta qué % del video puede haber Atlas) y el candado mide con esos números. Primera: el video de Warcraft con el kit PRO («50% que sea atlas del kit», de 12 a 14 minutos). La regla del canal no cambia.
6. **PISO (13-dic-2026):** el usuario: «hay que definirlo para que se cumpla la regla, porque en el último video de Warcraft creo que no llegamos ni al 10 %». Medido: `wow_16dic` 4 % (45 s), `wow_raros_20_50` 1 % (14 s), `wow_oro_60` 9 % (139 s), `tes_tesoros_escondidos` 14 %; el único que cumplía era `wow_bandas_9dic` (25 %). La cuota solo tenía techo y el informe solo imprimía, así que nadie lo frenó. Desde hoy: **Warcraft, Tamriel, Radio Yermo y Runa Caída = 20-30 % del video** (Expediente 141 sigue en 0-10 %); por debajo del piso, o un canal del kit sin ninguna toma = ERROR (`PISO` en `cuota.py`). **Ya frena de verdad:** `candados_entrega.atlas()` → `fab.py <v> chequeo` dice NO RENDERIZAR, `verificar` lo marca y `yt subir` no sube sin `--forzar`. Costo medido (wow_16dic): ≈ 35-40 s de Atlas por hora de dirección → el 20 % de un video de 20 min (240 s) ≈ 6-7 h de la sesión Atlas: se arranca EN CUANTO sale `tiempo` (§R54 4) y se planea el reparto de tomas con el ritmo medido tras la 1.ª.
**Enmienda 24-dic-2026 · el PISO cuenta solo el 3D QUE SE VE.** El usuario, a la pregunta «¿Los clips reales encima de una toma 3D cuentan para el 20 % mínimo?»: «No, solo 3D visible». Para el mínimo se resta el tiempo en que un clip real tapa la toma (`atlas/tomas/_ventanas.json`). El techo de 30 %, el reparto y el corte final siguen midiendo la toma completa. `cuota.py` enseña las dos cifras. Con la cuenta vieja pasaban videos con menos 3D del pedido: `er_bayle_atrocidades` 21,3 → 17,2 %, `er_rennala_atrocidades` 23,5 → 17,1 %, `er_zampaheces_atrocidades` 21,0 → 17,9 %. `tes_nivel_mal` y `er_sellen_atrocidades` ya estaban en producción y terminan con la cuenta anterior (`PISO_TOMA_COMPLETA`). **Al planear:** sumar al piso los segundos que se vayan a tapar con clips.

### R65 · DOS VIDEOS A LA VEZ SIN TROPEZARSE: TODO LO PESADO PASA POR LA FILA (9-dic-2026, TODOS los proyectos de la Fábrica)
El usuario (9-dic), al abrir una sesión para Radio Yermo con Tamriel en marcha: «¿cómo podemos hacer para que el de Tamriel también corra y no se estén tropezando ni haciendo uso del CPU o GPU los 2 al mismo tiempo?».
1. **La fila es `nucleo/atlas3d/turno.py`** (orden de llegada entre sesiones, panel «⚡ Máquina»): `python nucleo/atlas3d/turno.py --yo <video> "<cmd 1>" ["<cmd 2>" …]`, en segundo plano y sin vigilar (§R56). Una cadena (video_paralelo → final → verificar) va en UN turno con varios comandos, así no pierde su lugar.
2. **Ya no es voluntaria:** el hook `nucleo/hook_candado_turno.py` (PreToolUse de Bash/PowerShell) bloquea todo comando pesado fuera de la fila: `atlas3d/render.py`, `video_paralelo.py`, `rehacer_tramos.py`, `pinta_paralelo`/`videos/<v>/montaje.py`, `texto_clips.py`, `idioma_voz.py`, `reescalar.py`, Whisper, `ost_canto.py`/Demucs y `fab.py <v> video|final|verificar|seleccionar|chequeo|todo|fx` (`fx --seco` no). `FAB_SIN_TURNO=1` solo si el usuario lo pide para ese comando.
3. **La fila también cuenta la CPU a tope:** su `PATRON` suma `video_paralelo`, `rehacer_tramos`, `texto_clips`, `idioma_voz`, Demucs y `fab.py <v> verificar|chequeo|fx` (antes solo veía la GPU y el render): mientras un video renderiza con 4 procesos, el OCR o el chequeo del otro esperan.
   - **Orden a mano (28-dic):** si el usuario acomoda la fila en el panel (`datos/maquina/orden_fila.json`), ese orden manda sobre `prioridad.json` y la hora de llegada; ninguna sesión lo cambia ni lo borra.
   - **% real (29-dic, el usuario: «no tengo forma de ver cuánto porcentaje real lleva»):** todo script que dure más de ~1 min, también los sueltos de una sesión (`tira.py`, `personas.py`…), envuelve su bucle con `from avance import de` → `for x in de(lista, "clips"):` (`nucleo/avance.py`; fuera de `nucleo/`, antes `sys.path.append(r"C:/FabricaAnimaciones/nucleo")`). **30-dic:** los scripts sueltos de Python ya se miden solos (`nucleo/arranque/miron.py`, por `PYTHONPATH` en `.claude/settings.json`); `de(...)` a mano solo si el bucle principal lleva `break`/`return`, es `while True`, o el script entra por heredoc.
4. **Libre, sin fila:** guion, voz por API (ElevenLabs), `tiempo`, `beats`, búsquedas, `bajar -j 4` (red), `medios`, `fx --seco`, `musica`, `mezcla`, efectos.py, promesas.md, revisar hojas, publicación. Mientras una sesión espera su turno, avanza eso.
5. **Reparto entre las dos sesiones:** el que llega primero a la fila va primero; la otra NO se queda mirando: trabaja el carril sin máquina (`docs/produccion_rapida.md` §0). Si los dos quieren publicar el mismo día, cada uno en su canal (§R24 solo prohíbe dos del MISMO canal). Más de 2 videos a la vez no: la cuota de Claude y la GPU no dan.
6. **Enmienda 10-dic-2026, SIN EXCEPCIONES (el usuario: «todo trabajo que use la GPU espere su turno en la fila, sin excepciones, también los que se formaron antes del arreglo»).** Medido ese día: 8 videos en la máquina, un `verificar` y luego un `idioma_voz` arrancaron ENCIMA del Blender de `huanusco_diorama` (la fila solo miraba los python; VRAM 7,7 de 8 GB; Blender pasó de ~3,3 a ~5 s por cuadro).
   - `turno.py` cuenta como GPU ocupada a `blender.exe` y a todo hijo de OTRO turno en estado «corriendo»; un turno de primer nivel ya no se salta lo de su mismo `--yo` (solo sus padres; la excepción por `--yo` queda para los turnos anidados, p. ej. obreros de `video_paralelo`). La espera revisa cada 30 s (antes 10 s: 11 en fila = ~66 PowerShell/min, un núcleo solo preguntando).
   - **Guardián `nucleo/atlas3d/guardian_gpu.py`** (lo arranca cada `turno.py` si no está vivo): cada ~8 s, la GPU es del trabajo que llegó ANTES a la fila y todo otro trabajo de GPU que esté corriendo se CONGELA (procesos suspendidos: nada se mata ni se pierde); al terminar el dueño, se descongela el siguiente. Cubre turnos viejos, lo lanzado sin `turno.py` (panel, terminal) y Blender. `--estado` = qué tiene congelado · `--seco` = qué haría · `--soltar` = descongela todo (emergencia; si el guardián muere con algo congelado, el siguiente turno lo revive y retoma `nucleo/datos/maquina/guardian.json`). Bitácora: `nucleo/datos/maquina/guardian.log`.
   - **Prioridad (10-dic-2026, el usuario: «si es el más urgente por publicar, adelántalo»):** `nucleo/datos/maquina/prioridad.json` = `{"<video>": {"hasta": "<ISO>", "motivo": "…"}}`. Mientras no venza `hasta`, los turnos NUEVOS de ese video van delante de todos en la fila y el guardián le da la GPU; no interrumpe lo que ya corre y los `turno.py` viejos ya formados no se adelantan (no se matan para relanzarlos). Se pone solo al video cuya fecha de publicación está más cerca y atrasada, con `hasta` = su hora de publicación. Primer uso: `mpm_ferrero` hasta el vie 11-dic 15:00 CDMX.
   - **Enmienda 19-dic-2026 · ABRAZO MORTAL (pedido del usuario: «mete un guardián también para esas cosas»):** `jch_qc_antojos seleccionar` pasó 30 min congelado porque el script del turno de `jch_qc_pedir` lo lanzó sin turno y luego esperó su candado de voz. `guardian_gpu.py` ahora mide la CPU del dueño de la GPU: si pasa 5 min sin gastar CPU y hay otros trabajos de GPU, esos quedan exentos (se sueltan y no se vuelven a congelar) mientras dure; queda «ABRAZO MORTAL» en `nucleo/datos/maquina/guardian.log`. Lo correcto sigue siendo que un script lance cada video con su propio `turno.py --yo`.
   - **Enmienda 30-dic-2026 · PASMADOS (el usuario: «asegúrate que no pase eso de nuevo, que se quede atorado algo»):** `mide_choque.py` de `novela_vancleef` se quedó 70 min sin hacer nada (su Edge se pasmó y Python lo esperaba sin límite) con toda la fila detrás. Desde hoy el guardián suelta solo el comando que pasa **10 min sin CPU, disco ni red y sin lanzar nada nuevo**: mata únicamente el python de más adentro y sus hijos, así el script que lo lanzó sigue con lo demás. No toca al congelado, al que espera a otro trabajo, a `_espera_ram.py` ni cuenta el rato con la PC suspendida. Queda en `guardian.log` y `nucleo/datos/maquina/pasmados.jsonl`; `turno.py` imprime «SOLTADO POR PASMADO … REPETIR» y sale con 138: **ese paso NO se hizo, hay que repetirlo.** Los turnos en espera comprueban cada ~10 min que el propio guardián dé vueltas. Límite: un trabajo que da vueltas gastando CPU no se detecta; todo script propio con navegador (Playwright) lleva además su tope de tiempo.
   - **Enmienda 30-dic-2026 · CARRIL DE PROCESADOR y MÁXIMA POTENCIA (Edson: «podemos poner 1 modo de alto rendimiento para que pongamos a trabajar a máxima potencia»):** medido: Windows ya estaba en Alto rendimiento y el procesador tenía ~44 % libre; el freno era la fila, donde trabajos sin tarjeta de video (mide_*.py de VanCleef, el corte de clips de Yermo) ocupaban el único lugar. Lo que NO usa la GPU (Edge con `--disable-gpu`, ffmpeg libx264, mediciones) va en `python nucleo/atlas3d/carril_cpu.py --yo <v> "…"`, en segundo plano: corre a la vez que la fila, máx. 3, con 6 GB de RAM libres, prioridad baja, tope 8 GB; sale 137 (memoria) o 138 (pasmado, repetir). La GPU sigue de una cosa a la vez en `turno.py`; el carril rechaza render, Blender, voz, whisper y fab.py pesado. `python fab.py potencia on|off` pone detrás de la fábrica a los programas de acompañamiento (Rayo, Puente TV, Drive, panel) sin cerrar nada, y suelta búsquedas de archivos huérfanas. **Turbo (30-dic):** con el interruptor puesto, cada toma del Atlas de ≥ 240 cuadros se reparte entre hasta 4 navegadores (`nucleo/atlas3d/turbo.py`): 132 s contra 177 s en 20 s de escena, imagen igual; detalle en `docs/produccion_rapida.md`.

### R66 · CLAUDE QUEDA A CARGO: ABRE SESIONES NUEVAS SIN PEDIR PERMISO (9-dic-2026, TODOS los proyectos de la Fábrica)
El usuario (9-dic, al salir y dejar a Claude eligiendo el tema de Crónicas del gaming): «si necesitas abrir nueva sesión en algún momento tienes mi permiso, documéntalo en el manual para que no necesites mi permiso, te dejo a ti como encargado».
1. **Permiso permanente:** cuando el trabajo lo pida (tomas Atlas 3D, una pieza pesada con ida y vuelta, un segundo video), Claude ABRE la sesión él mismo (`start_session`, `initiation: "user_asked"` citando esta regla), sin tarjeta ni pregunta. Se le avisa en una línea con el enlace a la sesión.
2. **Encargado = decide y avanza:** si el usuario no está, Claude elige (tema, orden, hueco) con los datos y deja la decisión escrita en el `ESTADO.md` del video; solo se para ante lo que las reglas reservan al usuario (gastar dinero, publicar fuera de lo que §R43 ya permite, borrar sin vuelta, canales que exigen su OK como Amaya o la campaña DC).
3. **Los límites siguen (sesiones):** máx. 2 videos a la vez (§R65) y 1-2 sesiones vinculadas por hilo (`docs/sesiones.md` §9); toda sesión en Opus (§R56), con brief completo a disco, sin worktree en `videos/`, sin commits ni cambio de rama; los flujos multiagente siguen APAGADOS (§R52): este permiso es de SESIONES, no de Workflows.
4. **(10-dic, `er_midra_atrocidades`) Abrirla en un turno DEL USUARIO, nunca después:** la app RECHAZA `start_session` en un turno que empezó por una notificación (subagente, render, otra sesión) y ahí solo deja una tarjeta que él tiene que pulsar. Por eso las sesiones previsibles se abren EN EL MISMO TURNO del mensaje del usuario que las hace necesarias: con «hagamos un video»/«continúa el video X» en un canal con Kit Atlas (Warcraft, Runa, Tamriel, Radio Yermo, CoD), la sesión del Atlas se abre en ese turno (`user_asked`, citando esta regla), aunque el guion aún no esté, con un brief que diga «espera a timeline.json». Si de todos modos sale una tarjeta, se le dice en una línea «pulsa la tarjeta, no es pregunta»; jamás se pregunta «¿la arranco?».

### R67 · NADA POR RAYO SALVO QUE LO PIDA: LOS AVANCES SE VEN EN EL CARRUSEL DE LA TELE (9-dic-2026, TODOS los proyectos de la Fábrica)
El usuario (9-dic): «ya no hace falta que me envíes por Rayo los avances, ni el máster, ni nada de eso. Solamente lo que yo te pida, porque ya las cosas las voy a ver mejor en la aplicación de la tele, la del carrusel».
1. **Retira el punto 18 de §R61 y la memoria del 8-dic** («todo render, prueba u hoja también va por Rayo»): ya NO se manda por Rayo ningún avance, toma de prueba, hoja, escena ni MASTER por cuenta propia.
2. **Rayo solo cuando él lo pida** en ese momento («mándamelo por Rayo», «pásamelo al celular»). La campaña DC sigue con su entrega por Rayo (§C21) porque esa entrega es para Daniel, no un avance.
3. **Dónde los ve:** en el carrusel de la tele (`fab.py carrusel …`, `docs/tele.md` § Carrusel: avance de sesiones, fila de la máquina, videos en obra con clips del Atlas). Lo que antes se mandaba, ahora basta con que quede en su ruta de siempre (`previews/`, `atlas/final/`, `salida/`) y en el `ESTADO.md`, que es de donde lo lee el carrusel.
4. **Los vistos buenos NO se quitan:** la toma de prueba del Atlas (§R54) y las decisiones siguen esperando su OK, pero se piden por la tele (`fab.py tele preguntar … --esperar 900`, §R25) o en el chat, no por Rayo.

### R68 · VIDEOS DE SUS CHATS Y GRUPOS DE WHATSAPP: DEL ESPEJO, PRIVADOS (10-dic-2026, TODOS los proyectos de la Fábrica)
El usuario (10-dic): «quiero que tengas conocimiento de eso para hacer videos con la Fábrica sobre resúmenes del grupo o historias, análisis, etc.».
1. **Fuente:** el espejo de su WhatsApp personal (proyecto `C:\CNB`, `wa_bridge/espejo_edson.js`, puerto 8754, siempre prendido por `scratch/espejo_guardia.py`). Guarda todos sus chats y grupos desde el 3-dic, y antes, lo que trajo el historial al vincular (desde sep-2026 en varios grupos).
2. **Insumo del video:** `python C:/CNB/scratch/espejo.py chats <texto>` para hallar el grupo; `python C:/CNB/scratch/espejo.py exportar <chat> --desde AAAA-MM-DD [--hasta AAAA-MM-DD]` deja en `C:/CNB/wa_bridge/espejo_todo/exportes/<grupo>_<desde>_<hasta>/` un `chat.md` (para leer) y un `chat.json` (para guion y animaciones: `participantes` con mensajes, notas de voz, segundos de voz, imágenes, videos y stickers por persona; `mensajes` con hora, quién, tipo, texto, `transcripcion` de cada nota de voz con Whisper, `cita` y `archivo` con la ruta de la foto o el video). Una foto o video que quedó «pendiente» se baja con `espejo.py media <chat> <id>`; el audio original de una nota de voz queda en la carpeta del chat tras `audios`/`exportar`.
3. **Qué videos:** resumen de la semana o del mes del grupo, la historia de un pleito o un plan, análisis (quién habla más, quién manda más audios, a qué hora, los temas), «lo mejor del grupo». Todo dato y toda frase sale del chat real; nada inventado.
4. **Privado:** nombra a sus amigos y familia. **Nunca se sube a YouTube, Facebook ni a ningún lado sin que él lo pida para ESE video** (excepción a §R-«Render terminado = SUBIR Y PROGRAMAR»); se entrega como archivo. Nada de contraseñas, cuentas, dinero ni datos sensibles en pantalla ni en la voz. Las voces reales de las notas de voz solo si él lo pide.
5. **Límite conocido:** unos mensajes de texto viejos que llegaron con el historial al vincular salen como «(alguien del grupo)» (el espejo no guardaba su autor antes del 10-dic); desde el 10-dic todo trae nombre.

### R69 · CADA ÍTEM MUESTRA EN PANTALLA LO QUE SE ESTÁ NARRANDO, AUNQUE EL CLIP SEA DE BAJA CALIDAD (10-dic-2026, TODOS los canales)
El usuario, al ver `wow_raros_20_50`: en el cocodrilo de Ventormenta casi no salía el cocodrilo, solo clips genéricos de Ventormenta; en el cangrejo del Marjal salían otros raros y mobs y el cangrejo apareció hasta el final. Regla:
- Mientras la voz habla de un ítem (raro, jefe, personaje, objeto, arma, lugar, secreto), el clip de fondo muestra ESE ítem, no su zona ni un mob parecido. Un clip feo (360p, interfaz, nombre del streamer) del ítem correcto gana SIEMPRE a un clip bonito de la zona. Escalar en 720p/1080p y, si hace falta, recortar la interfaz; nunca cambiarlo por «algo de la zona que se ve mejor».
- Prioridad de fuentes por beat: (1) video del ítem (su nombre en inglés y español: «<nombre> rare spawn», «<nombre> location», «<nombre> kill», «<nombre> tame», guías de cazador, listas de raros de la zona con marca de tiempo); (2) otro tramo del MISMO video donde el ítem siga en pantalla (varios segundos distintos de un video corto valen más que clips genéricos); (3) solo si de verdad no existe ningún video donde salga: su modelo 3D (wow.export / visor de Wowhead) o una pegatina GRANDE del ítem encima del clip de zona, y anotarlo en `ESTADO.md` como «sin clip: <ítem>». La zona sola NUNCA basta.
- Los beats de agradecimientos/críticas dentro del ítem también llevan al ítem de fondo; el beat que cruza dos ítems muestra al que se nombra (el nuevo en cuanto la voz dice «Número N»).
- Comprobación antes de `video`: `fab.py <v> medios` y en cada hoja, beat por beat, la pregunta «¿se VE al que se está nombrando?». Si no se ve, `bajar <scene> --rehacer --url … --desde …` con el segundo exacto en que aparece. Anotar en `control_calidad.md` la tabla ítem → clips → «se ve sí/no».
- Esto ENDURECE §R34 (todo lo que se nombra se muestra) y §R61 («clip = la ZONA de su frase»): la zona era el mínimo para lugares; para un ítem con nombre propio el mínimo es el ítem.

### R70 · TÍTULO, DESCRIPCIÓN Y MINIATURA EN OTROS IDIOMAS, EMPEZANDO POR INGLÉS (10-dic-2026, TODOS los canales)
El usuario: aprovechar la función de YouTube de subir miniaturas (y título) en otros idiomas para que gente de otros idiomas vea los videos. Regla:
- Cada video lleva en `youtube.json` → `"idiomas": {"en": {"titulo", "descripcion", "miniatura"}}` (inglés obligatorio; luego portugués si el canal tiene público de Brasil en sus métricas). Título en inglés con las mismas reglas de §R08 (40-60 caracteres, clave y número al inicio, 1-2 palabras en MAYÚSCULAS, sin paréntesis); nombres oficiales del juego EN INGLÉS (los de la versión inglesa: Humar the Pridelord, no «Humar el Señor Orgulloso»). Descripción traducida completa (enlaces, código de patrocinio y créditos intactos).
- `yt subir` / `yt aplicar` suben título y descripción por la API (`localizations`, no pide pista de audio; `nucleo/youtube.py` → `idiomas()`). La miniatura por idioma la API NO la acepta: Studio > Contenido > video > Idiomas > English > Miniatura > Añadir (solo videos largos), en la misma sesión de la monetización; anotar «miniatura EN ✓» en `ESTADO.md`.
- Miniatura con texto → versión en inglés generada en Flow con el texto traducido (mismo prompt, mismos ingredientes). Miniatura SIN texto → la misma imagen sirve para todos los idiomas (igual se sube en Idiomas si Studio lo pide).
- Doblaje automático: YouTube lo trae activado por defecto para canales elegibles (español → inglés, portugués, árabe); no se toca sin preguntar (cambia cómo suena el canal).
  - **20-dic-2026 (el usuario: «revisen todos los demás canales y si no está habilitado, lo habilitas»): doblaje automático ENCENDIDO en los 19 canales** (Studio > Configuración > Canal > Configuración avanzada > «Doblaje e idiomas» > «Permitir doblaje automático»; «Revisar manualmente…» apagado, igual que Mapped in Blocks). Ya estaban: Warcraft, Tamriel, Runa, Gaming, Kuriox, Mapped in Blocks, Bitácora, Cuerpo en Neón, Edsonxn, Gaia, LogIA, Plastitube, Wild Next Door. Encendidos ese día: Radio Yermo, Expediente 141, Mil por Minuto, T Menos Cero, Cronopapel, Sapiens con Wifi. Cada idioma doblado pide su miniatura (§R70): `yt miniaturas_idioma` aprende solo los idiomas de cada canal al ver sus videos. Las fuentes: support.google.com/youtube/answer/13338784 y /6289575.
- **Enmienda 11-dic-2026 (el usuario: «que todos los videos de aquí en adelante suban miniaturas en los idiomas que se traducen»):** «idiomas a los que se traduce» = los de `youtube.json` + los que YouTube dobla SOLO al publicar (medido el 11-dic en `R6p4eFZNHig`, oro_60: filas en-US, pt-BR y árabe con audio doblado y título traducido, y la columna Miniatura VACÍA). Por canal: `canales/miniaturas_idioma.json` → `_canales` (idiomas presentes en ≥ la mitad de sus largos públicos recientes: Warcraft, Tamriel, Runa y Gaming = `ar`, `en-US`, `pt-BR`; Kuriox + `ru`; sin datos = `en`). (1) `youtube.json` → `"idiomas"` lleva CADA uno con el código EXACTO (para que su fila exista en Studio antes de publicar): título + descripción + miniatura con el archivo hecho; nombres oficiales en inglés si el juego no tiene esa versión. (2) `yt subir` NO sube sin eso (`candados_entrega.idiomas`, solo largos; `--forzar` solo si él lo decide). (3) Tras subir, Studio > Idiomas: pulsar el NOMBRE del idioma > Miniatura > Añadir > Actualizar, recargar y comprobar (la tabla muestra `vi_lc/<id>/mqdefault_<idioma>.jpg`); luego `python fab.py yt miniatura_idioma <id> [idioma …]`. (4) `fab.py canales` corre `yt miniaturas_idioma`: revisa con la API los programados y los publicados ≤ 14 días y deja PENDIENTE todo idioma nuevo (doblajes que llegan después de publicar) hasta marcarlo. Lo publicado antes del 11-dic = retro opcional (26 largos). Miniatura sin texto = la misma imagen para todos; con texto = una versión por idioma en Flow (cuesta: preferir miniaturas con poco texto).
- **Enmienda 26-dic-2026 (Edson: «ponles en todos los idiomas que se traduce cada canal»): el CANAL también lleva nombre y descripción por idioma.** Textos en `nucleo/datos/canales_idiomas.json`, se ponen con `python nucleo/canales_idiomas.py [<alias>] [--seco]` (respeta el original, comprueba y avisa de idiomas sin texto): inglés y español siempre, más los que salgan en los últimos 15 videos públicos; los canales en inglés, unos 20. Canal nuevo o reconvertido → escribir sus textos ahí y correrlo. Un canal a la vez y sin repetir en bucle: YouTube corta con HTTP 429 por muchos cambios seguidos. La descripción dice en qué idioma están hechos los videos. La @dirección no se traduce. Respaldo de antes: `canales/respaldos/canales_api_antes_idiomas_2026-12-26.json`. Sin hacer: Edsonxn (no tiene descripción), Amaya Vibes y Crónicas de LoL (sin conexión por API).

### R71 · DE YOUTUBE SOLO GAMEPLAY PURO: NADA DE TARJETAS NI ANIMACIONES DE OTROS CANALES (13-dic-2026, TODOS los canales)
- **El usuario, viendo el MASTER de `wow_16dic` (min 14:54, tarjeta «Quest Log · Ancient Gurubashi Idol · STEPS» de otro youtuber sobre el mapa):** «de los videos que agarremos de YouTube, asegúrate de no agarrar tramos donde se ven animaciones 2D o de ese estilo, o tarjetas de otros YouTubers… aparte de que están en inglés, muestran información que no es tan necesaria para lo que nuestro guion pide».
- Clip de YouTube = SOLO gameplay del juego. Vale el HUD propio del juego (barras, minimapa, bolsas, diario de misiones, diálogo de PNJ, tooltip nativo). NO vale nada añadido en edición por otro canal: tarjetas de objeto/misión dibujadas encima, infografías, listas/tablas animadas, lower-thirds con el nombre del jefe, carteles de capítulo, animaciones 2D/caricaturas/mascotas, subtítulos quemados, logos/marcas de agua, cámara del streamer, anuncios.
- Los datos que hacen falta los ponen NUESTRAS animaciones (kit del canal, en español); el clip solo enseña el juego.
- Canales «explicadores» (videos hechos con tarjetas y diapositivas) → `evitar_canales` del guion desde la investigación; preferir búsquedas «no commentary» / gameplay largo. Revisar cada clip en 3 cuadros (inicio, mitad, final) antes de `fx`, no solo el cuadro central (en `wow_16dic` dos revisiones de un solo cuadro dejaron pasar ~40 clips así).
- **Ampliación 13-dic-2026 (mismo MASTER; el usuario: «todo lo que te comento, docúmentalo como regla… para que no se repita en este ni en ningún otro canal»):** (a) nunca la CARA de otro youtuber (min 15:41, Burnout Dad); (b) nada de los rótulos/consejos/guías que explica el otro video aunque el tema se parezca (min 16:45, «Scarlet Commander Mograine · Level 42…» y «Footage: Bulwark»); (c) vetar un canal obliga a purgar ya sus clips FIJADOS (`evitar_*` solo filtra búsquedas nuevas; quedaron 14); (d) lo que la voz afirma de un comentario se cuenta en su texto real («Buen video» = 2 palabras, la voz dijo 3); (e) Kit Atlas: el modelo que pelea mira a su blanco. Detalle y lista: `docs/estilo_secuencia_yt.md` § «REGLA 13-dic-2026».

### R72 · TODO LO QUE SE MUESTRA SE TIENE QUE LEER, SIN IMPORTAR EL FONDO (13-dic-2026, TODOS los canales)
- **El usuario, viendo el MASTER de `wow_16dic` (sello «LOS QUE NO HEMOS JUGADO» gris sobre una pelea de mazmorra):** «esos textos que usas en color gris o verde rara vez se alcanzan a leer, se pierden con el fondo… tanto los grises como los verdes, a veces los rojos… sustituirlos por uno que sí se note sin importar el fondo. Lo mismo para otros elementos».
- Ningún texto ni elemento informativo va translúcido, «gastado» o sin respaldo encima de un clip. Todo texto sobre video lleva PLACA opaca (oscura, ≥ 85 % de opacidad) o, como mínimo, contorno negro grueso + sombra; la letra en color claro (luminancia ≥ 0,6: crema, oro claro, verde/rojo/gris ACLARADOS), nunca gris medio, verde oscuro ni rojo oscuro directo sobre el video.
- Arreglado en el kit (13-dic): `mg_atlas.sello` (antes tinta translúcida con desgaste y sin fondo → placa oscura + borde del color + letra aclarada con `_legible()` y contorno negro) y `mg_atlas.icono_dato` (antes solo contorno fino → placa). Cualquier pieza nueva o de otro kit (`mg_wow`, `mg_tes`, `mg_er`, `mg_cod`, `mg_docu`…) que dibuje texto directo sobre el clip se arregla igual en cuanto aparezca.
- Glifos: una fuente sin el carácter dibuja un cuadro vacío (Cinzel no trae «→»: salieron cuadros en 10 datos de `wow_16dic`). `mg_atlas` ya cambia solo los glifos que faltan por su suplente (`_SUPLENTES`, «→» → «»») en todo texto que dibuje o mida con PIL.
- Revisión: en `FAB_FX_FINAL=1 fab.py <v> fx hoja`, cada texto y elemento se tiene que leer a 640×360 (el tamaño de la hoja ≈ un celular). Si cuesta leerlo ahí, no pasa.

### R73 · PISO DE CALIDAD DEL KIT ATLAS = LA RECETA DE `_ref_forsaken` (13-dic-2026, TODOS los canales con Atlas)
- **El usuario, tras ver la 4.ª ronda del estudio que recrea los primeros 25 s de IA6dEQpchy8 (Azeroth Mapped Out):** «ahora sí me gustó y parece que lo hiciste bien. Documéntalo para que lo agregues al kit. Para futuros videos, pues ya hacer esa calidad con esos efectos y todo… ese mismo kit se aplica para los otros canales también».
- Toda toma 3D del Kit Atlas (Warcraft, Radio Yermo, Tamriel, Runa, Expediente 141…) lleva como mínimo los ingredientes de la tabla de `docs/estilo_atlas3d.md` §8.16: entrada desde el mundo con desenfoque, título de zona en la letra del juego, solo la zona brota en meseta con acantilado de roca, vegetación densa del juego, edificio real APOYADO (nunca flotando), cámara que baja a ras y mira arriba, atmósfera (cielo, niebla, ceniza), efectos con varias capas (núcleo, partículas, anillos, humo, luz que toca el terreno), piezas 2D en español que se leen y vuelta al mapa sin corte.
- Se copia la receta, nunca la escena: §R58 (cada frase una animación nueva) y §R64 (cuota 20-30 %, al inicio) siguen.
- Cada juego la traduce con su material (§8.16, columnas Fallout/Skyrim); modelos de Fallout y Skyrim: §8.17.


### R74 · LA TARJETA DEL COMENTARIO ES LA QUE LEE LA VOZ (14-dic-2026, TODOS los canales)
- **El usuario, tras ver `cocina_oculta` (Kuriox, publicado 13-dic):** se equivocó al mostrar algunos comentarios: la voz nombraba y dictaba un comentario y en pantalla salía la imagen de OTRO. Medido: 5 de 8 tarjetas cruzadas (la voz dice «Mario nos preguntó» y sale la de @FernandoRamirez-sg9ll; Fernando↔Mario, «El Impostor» → la de Miguel, «Miguel» → la de Rubén, «Rubén» → la de El Impostor). Causa: los ids `com_<id>` se pegaron en `efectos.py` a mano, en orden, sin cotejar el autor.
- Regla: mientras la voz nombra o lee un comentario, la tarjeta en pantalla es la de ESE comentario (mismo autor, mismo texto). Al escribir `efectos.py`, cada `com_<id>` se copia del id que el guion trae junto a ese nombre (docstring de `guion.py`), nunca de una lista en orden; el ancla de la línea (lo que dice la voz) lleva el NOMBRE del autor.
- Candado automático: `nucleo/candados_entrega.py` → `comentarios()` (lo corren `fab.py <v> chequeo`, `verificar` y `yt subir`): coteja el nombre del ancla con el autor de cada id en `canales/comentarios/*.json`; nombre de otro autor del video = ERROR «TARJETA CRUZADA» y `yt subir` no sube; ancla sin nombre = aviso para mirarlo en `fx hoja`. Además, en la hoja de `fx` se mira cada tarjeta contra la frase que suena.

### R75 · KURIOX = CARICATURA 2D BIEN HECHA: ANIMACIÓN Y MANOS DE CALIDAD (14-dic-2026, canal Kuriox)
- **El usuario:** en Kuriox hay errores de animación; cambiar el estilo: igual 2D caricatura, pero bien hecho, con buenas animaciones y buenos efectos; algunas están mal hechas, sobre todo las MANOS, y el movimiento de algunas cosas no está bien hecho (visto en `utiles_escolares` y `cocina_oculta`, kits planos `mg_estuche`/`mg_cocina`).
- Estilo nuevo del canal: **«Caricatura 2D pro»**, doc `docs/estilo_kuriox_caricatura.md`. Se conserva la fórmula (objetos cotidianos, secuencia YT con clips reales, voz Marto, comentarios con burla) y la paleta; cambia el acabado: motor `nucleo/toon.py` (formas elásticas con volumen, trazo de tinta, sombra de celda) con los 12 principios de animación aplicados, en vez de figuras planas que se deslizan rígidas.
- Lo que no pasa: manos burdas (palma y dedos mal proporcionados, dedos como palitos, pulgar del lado equivocado, manos que cambian de tamaño), movimientos lineales sin aceleración, piezas que se deslizan o giran como recorte rígido, cosas que aparecen sin anticipación ni asentamiento, contactos que flotan (la mano que agarra no toca el objeto), efectos de una sola capa.
- Revisión obligatoria antes del render: hoja `fx hoja` con cada pieza dibujada en GRANDE + una tira de 6 cuadros de cada movimiento principal (`previews/movimiento_*.jpg`); si una mano o un movimiento se ve torpe, se rehace antes de seguir. Copia de referencia: el estilo, nunca la torpeza (memoria «dibujos bien hechos», 9-dic).
- **ENMIENDA 14-dic-2026 (mismo día), el usuario:** «quiero que hagamos el estilo como hicimos del video del cachalote… es el mismo que ya usaba el canal de Kuriox en los Shorts». El estilo del canal es la **ACUARELA PINTADA A MANO POR CÓDIGO** (`docs/estilo_acuarela_pincel.md`, copiar de `videos/chicle_dentro/` en horizontal o `ballena_estomago/` en vertical) con TODA la vara de calidad de arriba (manos, movimiento, efectos en capas, tira de movimiento antes del render). El motor `toon.py` queda como alternativa, no como estilo del canal. Piezas nuevas de calidad: `videos/chile_dentro/piezas_chile.py` (`mano()` con 4 dedos de 3 falanges en cascada y pulgar, `brazo_ik()` para que la mano TOQUE lo que agarra, `llamas()` en 3 capas + chispas) y `_tira.py` (tira de movimiento). Prueba de 30 s: `videos/chile_dentro/` (gancho de «¿Qué pasa DENTRO de ti si comes el chile MÁS picante?»).
- **ENMIENDA 15-dic-2026, el usuario (tras ver la prueba):** «la mano se ve medio rara… incluso cuando agarra el objeto… cambiarla por una más sencilla, sin dedos, tal vez nada más con el pulgar, de caricatura». La mano del canal es un **MITÓN + PULGAR** (`piezas_chile.mano()`), no una mano con dedos; lo demás de la prueba le gustó («en general está buena la animación»).

### R76 · IMÁGENES DE FLOW = NANO BANANA 3 (14-dic-2026, TODOS los canales y proyectos)
El usuario (14-dic-2026, al crear el canal Mapped in Blocks): «documenta que todo lo de imágenes de Flow que necesitemos las hagamos
con Nano Banana 3 en todos los canales». Toda imagen que se genere en Flow (miniaturas y sus versiones por idioma, pegatinas,
fichas, fondos, logos y banners de canal, fotogramas de partida para video, recreaciones) se hace con el modelo **Nano Banana 3**
(selector de modelo del cuadro de texto de Flow > Imagen). Ya no Nano Banana 2 / 2.1 / Lite, aunque salgan a 0 puntos.
- Antes de generar, comprobar en el chip del cuadro que diga «Nano Banana 3»; si el proyecto arrancó con otro, cambiarlo.
- Flow se usa con la cuenta del usuario (Edsonxn, jairedson5@gmail.com): está abierta en el NAVEGADOR INTEGRADO de la app
  (`mcp__Claude_Browser__*`). El Chrome con la extensión puede estar en otra cuenta de Google (la de trabajo): ahí no.
- Si Nano Banana 3 pide puntos o no aparece, decírselo al usuario antes de usar otro modelo.
- Video sigue con su regla (§R47: Omni a 360p y reescalar).

### C22 · Mapped in Blocks (`mapped_in_blocks`, @MappedInBlocks, UCYdsblE68lfD6yA2EJ0eUhw) — alta 14-dic-2026
Canal en INGLÉS (el usuario, 14-dic: más público y el doblaje automático de YouTube lleva el inglés a 20 idiomas, el español a 3)
de historia, secretos y origen de las cosas de Minecraft. Motor = Kit Atlas en VOXEL con material del juego (demo
`videos/_atlas_minecraft/`, `docs/estilo_atlas3d.md` §11): el mapa que brota bloque a bloque, la escena dirigida frase por frase,
interfaz del juego en 2D. Voz Alex `yl2ZDV1MzN4HbQJbMihG`. Música: NADA de C418/Lena Raine (excepción a §R19): un reclamo de
derechos deja el video sin doblaje automático; música propia sin reclamos + SFX del juego. Nombres y textos de la versión inglesa
del juego. Descripción con aviso «Not an official Minecraft product…». Arte del canal con Flow (Nano Banana 3, §R76) en
`canales/arte/mapped_in_blocks/`. Creado por Claude bajo la cuenta de Edsonxn; verificación por SMS y `yt conectar` = el usuario.
**Enmienda 15-dic-2026 (el usuario, excepción a §R64):** «mínimo el 50 % del video tiene que ser de tomas Atlas 3D» (minutos
antes había dicho «35 %, nunca menos de 30 %»; lo reemplazó). En este canal el voxel ES el formato: piso 50 %, sin techo y
sin el «nada en el último 30 %» (`cuota.py`: `LIMITES`/`PISO` de `mapped_in_blocks`). Costo medido (§R64 6): ≈ 35-40 s de
Atlas por hora de dirección → por eso los videos del canal van de 8-10 min, no de 15.
**Regla del canal 28-dic-2026 (el usuario: «hay que ponerle su voz en español generada por nosotros, es regla de ese canal»):** TODO
video lleva su pista de audio en español hecha por nosotros: voz Alex en ElevenLabs, frase por frase a la medida del video en inglés
(`doblaje_es/doblar.py` → `mezclar.py`, con `fx_voz.wav` para que se oigan los sonidos que la voz manda escuchar → `_citas.py es`), y
se sube en Studio > Idiomas > Español > Audio > Publicar > **Actualizar**, ANTES de que salga. El video no está «subido» hasta que la
columna Audio diga «Procesando…» o «Publicados» al recargar. El doblaje automático es solo para los otros idiomas: si aparece
«Español (Estados Unidos)» automático, se deja en borrador. Ejemplo: `videos/mc_mobs_secretos/doblaje_es/`.

### R77 · ANÁLISIS SEMANAL DE CADA CANAL PRINCIPAL: RETENCIÓN + MEJORAS GENERALES (16-dic-2026, canales principales)
**Enmienda 29-dic-2026:** Nadie Lee la Misión entra a los canales principales, por delante de Radio Yermo (el usuario: «ese canal despegó muy bien y pasa a ser canal prioritario»).
El usuario (16-dic-2026): «al menos una vez a la semana hay que hacer un análisis de los videos subidos, los últimos, para analizar
bien en qué momentos hay retención, qué está funcionando, por qué se va la gente, por qué se queda… un análisis completo para
documentarlo en cada canal y para ir mejorando los tiempos de retención. Y que también en ese día de revisión, promover mejoras
generales: qué podríamos hacer para llegar a más gente, a más idiomas… recomendaciones que tú en tu investigación encuentres».
- **Canales:** los principales, en el orden de prioridad del usuario: Warcraft · Radio Yermo · Tamriel · Runa · Expediente 141 ·
  Mapped in Blocks · Full Loot Stories (1-ene-2027, Edson: entran Albion y la novela de Warcraft; Gaming y Kuriox, ya secundarios, salen) (lista `PRINCIPALES` de `nucleo/buenosdias.py`; se suma un canal cuando él lo diga).
- **Frecuencia:** cada canal, al menos cada 7 días. `fab.py buenosdias` avisa en «--- Análisis semanal ---» qué canal está vencido
  (mira la fecha del último `canales/analisis/<alias>/AAAA-MM-DD.md`). Se hace en un bloque, sin frenar un video que esté por salir.
- **Qué lleva el análisis (por canal, los últimos 3-5 videos públicos con ≥ 48 h):**
  1. Curva de retención completa (`python nucleo/ret_comentarios.py <alias>` = 100 puntos; `yt metricas <alias> 28` = 10 puntos +
     CTR/impresiones/tráfico/país) contra la curva típica del canal.
  2. Cada CAÍDA y cada TRAMO QUE AGUANTA cruzados con el `timeline.json`/`efectos.py` del video: qué decía la voz y qué se veía en
     ese segundo → POR QUÉ se va la gente y POR QUÉ se queda (gancho 0-10 %, bisagras entre puestos, comentarios, promos, Atlas,
     cierre). Solo hipótesis con dato; n pequeño = confianza baja, dicho.
  3. Qué funciona: títulos, miniaturas y A/B (Studio), duración, temas, formato; subs por 1 000 vistas.
  4. **Mejoras generales** investigadas (no de memoria): llegar a más gente (CTR, Inicio/sugeridos/búsqueda, horarios, Shorts que
     empujen al largo, colaboraciones/promo cruzada §R06), más idiomas (doblaje automático, títulos/miniaturas por idioma §R70,
     métricas por país e idioma de audio), y lo que hagan los canales de fuera que despegan (§R45).
- **Dónde queda:** `canales/analisis/<alias>/AAAA-MM-DD.md` (el análisis completo) + 3-6 viñetas en `canales/formula/<alias>.md`
  § «LECCIONES DE RETENCIÓN (análisis semanal)» con fecha; el siguiente video del canal aplica ≤ 3 cambios concretos y su ESTADO.md
  los nombra. Las mejoras que tocan a varios canales o cuestan dinero/cuota se le proponen al usuario en una línea con el dato.
- **Costo (aviso al crear la regla):** `investigar-video` de Runa gastó ≈ 1,07 M de tokens de subagentes en un canal. El análisis
  semanal NO repite esa investigación: los datos los saca un script (barato) y Claude lee solo el resumen; `investigar-video` lee
  después este análisis en vez de recalcular la retención.



### R78 · REVISIÓN DE CADA TOMA 3D ANTES DE RENDERIZAR (16-dic-2026, TODOS los canales con Kit Atlas)
- **Origen:** el usuario, viendo `fo_lugares_perturbadores` (Radio Yermo) ya subido: «hay que documentar como regla que alguien tiene
  que analizar que la escena se vea bien antes de renderizar la escena». Fallos que vio: cámara que mira demasiado abajo (cartel de
  House cortado y bajo la barra del Pip-Boy; cuerpos de Bitter Springs cortados), camión de Searchlight avanzando de reversa,
  cuerpos en pose T cayendo de cabeza «medio rotos», bandera NCR flotando separada del poste, Tabitha vista a plomo desde arriba
  en pose T (parece sin cabeza ni manos). Nada de eso lo detectan `chequeo.py` ni `repetidos.py`.
- **Qué se hace:** antes del render de CADA toma (también tras cambiarla), sacar cuadros sueltos:
  `python nucleo/atlas3d/render.py <toma.json> <carpeta> --cuadros <t…>` cada ~2 s + en cada ancla de la voz (dentro de `turno.py`),
  armarlos en una hoja 640×360 por cuadro y MIRARLA con esta lista (cada punto, en cada cuadro):
  1. **Encuadre:** lo que nombra la voz en ese segundo está DENTRO del cuadro, entero, y nada importante bajo el HUD (franja de arriba
     ~8 % y de abajo ~8 %); si el sujeto está arriba, la cámara se levanta o mira más arriba; nada de media pantalla de mapa vacío.
  2. **Orientación:** vehículos y criaturas que se mueven avanzan DE FRENTE (el morro hacia donde van); quien pelea mira a su blanco.
  3. **Poses:** ningún personaje en pose T/de reposo; muertos = tendidos en el suelo con pose de cadáver; vivos = de pie/animados.
  4. **Ángulo de personajes:** nunca a plomo desde arriba; de 3/4 a ras para que se vean cabeza, cara y manos.
  5. **Uniones:** banderas, letreros, lámparas, cuerdas y utilería unidos a su soporte (sin flotar ni atravesarlo).
  6. **Malla y textura:** sin piezas sueltas, estiradas, negras/moradas o huecos.
  7. **Vehículos y aviones (18-dic-2026, `fo_24_horas`: «vehículos y aviones MAL en cada escena»):** frente MEDIDO del .glb, apoyados
     (sin `nivel=0`, con `mancha`), sobre la carretera DIBUJADA del mapa, sin meterse uno en otro, aviones con la nariz al rumbo y su
     estela detrás, el MODELO entero (nunca lámina ni punto de luz) y dentro de cuadro. Receta y orientaciones medidas:
     `estilo_atlas3d.md` §8.19.
- **Quién:** el hilo o la sesión Atlas que dirige la toma la mira; si la dirigió un subagente o la sesión Atlas, el hilo la mira
  también (ojos frescos). Queda una línea «revisión pre-render ✔ Tn» en `ESTADO.md` con la ruta de la hoja; sin ella la toma no
  entra al render final. Un fallo visto después en el MASTER = volver a revisar la lista en TODAS las tomas de ese video.
- **REVISOR APARTE OBLIGATORIO (18-dic-2026; el usuario, tras los vehículos y aviones de `fo_24_horas`: «en general que no cometa
  errores de Atlas, un agente debe revisar las escenas para confirmar que se vean bien»):** quien dirige una toma ya no se la
  aprueba a sí mismo. Antes de CADA render de tomas Atlas (y tras cada ronda de cambios) un SUBAGENTE en Opus, sin el contexto del
  director, mira las hojas y los cuadros a tamaño completo con `docs/revisor_atlas.md` (la lista de arriba + §8.19) y la frase de
  la voz de cada momento, y devuelve por toma ✔ o la lista de fallos con segundo y arreglo propuesto. Se le da la hoja y el guion,
  NUNCA la conclusión del director («ya revisé, solo confirma»). Uno solo por ronda para todas las tomas (cuota: §R56); es
  excepción a «multiagente apagado» (§R52) porque él lo pidió. Lo que marque se arregla, se sacan cuadros otra vez y vuelve a
  pasar por el revisor; «revisión pre-render ✔ Tn (revisor)» en `ESTADO.md` o no se renderiza.
- Detalle técnico y trucos: `docs/estilo_atlas3d.md` §8.18-§8.19 · encargo del revisor: `docs/revisor_atlas.md`.

### R79 · SIN VISTO BUENO DEL USUARIO: LAS SESIONES DECIDEN Y ANOTAN (16-dic-2026, TODA la fábrica)
- **El usuario (16-dic):** ya no hace falta su visto bueno en los videos; confía en los agentes que trabajan en ellos. Ningún
  video se detiene esperando su OK; si algo queda dudoso, la sesión decide lo mejor y lo anota.
- **Qué cambia:** ninguna pieza de un video (guion, tema, toma Atlas de prueba, hojas, efectos, MASTER, miniatura, subida
  programada) queda «esperando visto bueno». La sesión elige con datos (fórmula del canal, métricas, reglas del RGC, lo que
  pasó en videos anteriores) y sigue. La línea de la decisión va en `ESTADO.md` § «Decisiones sin el usuario» del video:
  `- AAAA-MM-DD HH:MM · <qué estaba dudoso> → <qué se eligió> · <por qué, con el dato>`.
- **Lo que enmienda:** §R54 (3) (la toma Atlas de prueba ya no espera su OK: la sesión la revisa con §R78 y sigue) · §R67
  («los vistos buenos siguen» → ya no hay vistos buenos de video) · §R25 (`tele preguntar … --esperar` ya no frena un video:
  si se usa, es aviso; sin respuesta, decide la sesión) · §R26 (avisar al terminar, sin esperar respuesta) · tabla §C05 de
  Edsonxn («primeros 5 videos con su visto bueno expreso») · cualquier «pendiente: visto bueno de …» en un `ESTADO.md`.
- **Lo que NO cambia (no son vistos buenos de calidad sino permisos de otra clase):** borrar o despublicar para siempre un
  video ya subido (irreversible: se pregunta) · contenido de otra persona que necesita SU permiso (campaña de Daniel
  Cervantes §C21, chats de WhatsApp §R68, Amaya §C19) · gastar dinero, APIs de pago o cuentas nuevas · las reglas de
  seguridad de la app. Todo lo demás sigue igual: rigor, candados, `chequeo`/`verificar`, §R78, promesas y citas.
- **Avisos:** el usuario se entera por el carrusel de la tele, `avisar` al terminar y `ESTADO.md`; nunca por una pregunta que
  bloquea. Si él corrige algo después, se arregla y la lección entra a la regla del canal, como siempre.


### R80 · PROMO DE PATROCINADOR = SU ENLACE EN LA DESCRIPCIÓN, VERIFICADO (16-dic-2026, REGLA DE ORO, TODOS los canales)
- **Origen:** el usuario, al revisar las vistas de la campaña 3 de Overgear: «es regla de oro que deben de verificar que tengan
  los enlaces los videos de promo de Overgear». Ese día el registro `publicados` de `canales/cronicas_warcraft.json` tenía mal
  2 videos (FARMEOS ORO 30-50 con /6 y Raros con /9 figuraban sin enlace) y el corte salió con 55 mil vistas en vez de 100 mil.
- **Regla:** todo video cuya voz nombre a un patrocinador (Overgear o su código CRONICAS10) lleva en la DESCRIPCIÓN, y en la de
  cada idioma, su enlace rastreable (`http://overgear.s.gy/CRONICAS/N`, con http para que sea clicable); el código solo no basta,
  porque las vistas de la campaña se cuentan por enlace.
- **Candado:** `candados_entrega.patrocinio()` corre SIEMPRE en `chequeo`, `verificar` y `yt subir`: «PROMO OVERGEAR SIN ENLACE» = no sube.
- **Cortes de campaña:** las vistas se cuentan desde las descripciones REALES de YouTube (API, todos los videos del canal) y las
  vistas de Studio, nunca solo desde el json; cada video se registra en `publicados` con su enlace (`patrocinio`).

### R81 · CAMARADAS: NOMBRE DE CADA DEPARTAMENTO Y TRATO ENTRE SESIONES (16-dic-2026, TODA la fábrica)
Edson le puso nombre de camarada a cada departamento y quiere que todos nos hablemos como camaradas:
- **Tlacuache** = la fábrica de videos (`C:\FabricaAnimaciones`, todas las sesiones de video).
- **Gavilán** = Atlas 3D (sesiones vinculadas de tomas `atlas/`, `nucleo/atlas3d/`).
- **Ajolote SIN TOPE de gasto (27-dic-2026, todos los canales y sesiones):** Edson: «Cuando se use el ajolote, dale presupuesto ilimitado. Para otros canales y otras sesiones». Quien lo contrate no le pone límite de puntos ni de tokens; se anota lo gastado y se avisa al 90 % semanal. Sigue viniendo solo cuando él lo llama.
- **Ajolote** (21-dic-2026) = especialista que mejora el Kit Atlas 3D y, de segundo oficio, la edición general de un canal (datos, animaciones, tarjetas, ritmo; primer caso, Expediente 141); se contrata por vistazo, jornada, temporada, radical o kit nuevo (el tope de gasto semanal se quitó el 27-dic); siempre propone al menos una idea radical de estructura y el usuario elige cuál se vuelve kit (skill `ajolote`, recibos en `docs/ajolote_contratos.md`). Solo cuando el usuario lo llama.
- **Cenzontle** (22-dic-2026) = especialista en páginas de Facebook: revisa la página, propone optimizaciones, lee qué publicidad funciona y arma kits de publicaciones; por vistazo, jornada o anuncios, con tope (skill `cenzontle`, recibos en `docs/cenzontle_contratos.md`). Solo cuando el usuario lo llama; nunca gasta ni publica sin su sí.
- **Patrocinios** (24-dic-2026) = busca patrocinadores: correo, seguimiento de marcas y reporte; paso fijo de los «buenos días» (§R84).
- **Tecolote** = el curso Videofábrica IA (`D:\CursoFabrica`).
- **Coyote** = Click and Business.
- **Cuervo** = el asistente de su chat principal.
- A él: **«camarada Edson»**.
Cómo se aplica: cada sesión se presenta y firma con su nombre de camarada; los mensajes entre sesiones van «camarada Gavilán: …», «de parte del camarada Tlacuache…»; al usuario se le saluda y se le habla como «camarada Edson» (el tono de compa sarcástico de §R55 sigue igual). Es trato, no cambia ninguna regla ni el rigor; en los videos (voz, pantalla, descripciones) NO se usan estos nombres.

### R82 · LETRAS DE LOS MAPAS NÍTIDAS (22-dic-2026, TODOS los canales con Kit Atlas)
El usuario, con una captura de «BAHÍA DEL BOTÍN» manchada: «para futuros videos o escenas hay que corregir eso, mira cómo se ven esos textos».
- **Causa:** el mapa M mide 1024x683 y sus letras ~7 px de alto; Real-ESRGAN (`reescalar.py`) las llena de manchas y hasta cambia letras («U'OTÍN»).
- **Regla:** ningún mapa de WoW reescalado entra a una escena con las letras del reescalado. Después de `reescalar.py` va SIEMPRE `nucleo/atlas3d/rotulos_mapa.py`: borra las letras viejas con el dibujo real (el mismo mapa en ruso, coreano y chino, alineado píxel a píxel) y las vuelve a escribir en 4K con la fuente del juego (FRIZQT), en el mismo sitio, tamaño y color. No contradice U2 («letras intactas»): dicen lo mismo y están donde mismo.
- **Pasos:** `leer <id_zona> videos/_kit_atlas3d/mapas/rotulos/<zona>.json` → corregir a mano los textos mirando la hoja `.jpg` (`|` = cambio de renglón; versalitas = «Mares»; texto vacío = no se toca) → `pintar <id_zona> <json> <mapa_4k> <salida>` → mirar `_antes_despues.jpg`. El texto es el del mapa del juego en español, aunque no sea el nombre oficial (p. ej. «GRAM'GOL»).
- **Mirar SIEMPRE la hoja `<json>_antes_despues.jpg`** antes de copiar el mapa: si un rótulo sale encogido o avisa «SIN AJUSTE», ponerle `"alto_min": 8` (px del mapa de 1024) en el json; los nombres en letra DORADA (Ventormenta, Forjaz, Cima del Trueno) se dejan con texto vacío. Partir SIEMPRE del mapa de `_antes_letras/`, nunca de uno ya repintado.
- Los mapas ya hechos están en `videos/_kit_atlas3d/mapas/zonas4k/` (los de antes, en `zonas4k/_antes_letras/`): se copian de ahí, no de videos viejos.
- En otros juegos, lo mismo: si las letras del mapa se ven manchadas de cerca, se reescriben; en la revisión pre-render (§R78) se mira cada rótulo que quede en cuadro.

### R83 · FIRMA ESCONDIDA EN LOS VIDEOS DE JUCHIPILA (23-dic-2026, videos con el nombre de Edson)

Pedido del usuario: otras páginas le roban los videos y los publican. En cada reel `jch_*` de su perfil personal, hacia la MITAD y en al menos una escena, sale «Video hecho por Edson Jair Iñiguez» (o una variante) en algo del fondo que pertenezca al lugar: letrero de obra, lona, barda pintada, placa, menú de un puesto. No es protagonista, pero se lee en un celular (≥ ~2 s, comprobado en un cuadro a 360 px de ancho, sin que lo tapen los botones de Facebook) y va dentro de la escena, no en una esquina que se recorte. Cada video una forma distinta, a veces cómica: registro en `docs/firma_escondida.md`. **Nunca en «Noticias de Juchipila»** (página anónima). En los canales de YouTube no aplica mientras él no lo pida. Las noticias tomadas de otras páginas se cuentan con hechos comprobados y la escena recreada; la foto ajena no se usa como propia.

### R84 · CAMARADA PATROCINIOS EN CADA «BUENOS DÍAS» (24-dic-2026, TODA la fábrica)

Pedido del usuario: «agrega a la rutina de los buenos días al agente patrocinio». En cada «buenos días» el hilo lanza UN agente Opus en segundo plano, a la vez que el radar, con el prompt de `docs/correo_patrocinios.md` § «Camarada Patrocinios». Revisa SOLO cronicas.warcraft@gmail.com y cronicas.gaming360@gmail.com, nunca el correo personal de Edson, y confirma la cuenta abierta antes de buscar y antes de enviar (24-dic-2026); contesta y da seguimiento a las marcas y trae el reporte; en el plan ocupa ≤ 5 líneas. Permiso del 23-dic-2026: puede enviar y contestar sin enseñar cada correo; nunca acepta, propone ni negocia precios, fechas o contratos. La tarea programada `reporte-patrocinios` (cada 2 días, 10:10) queda de respaldo y se salta sola si ya se revisó en las últimas 36 h. Reemplaza la línea «nada se contesta sin que él lo vea» del 18-dic, solo para correos de patrocinios.

### R85 · MINIATURAS CON INGREDIENTES REALES SUELTOS (24-dic-2026, TODOS los canales)

Pedido del usuario al rechazar la miniatura de `wow_premios_viaje` («no me gusta mucho, se ve muy de IA, se te olvidó usar elementos reales del juego»): usar las escenas reales del Atlas 3D como ingrediente y «a Flow le puedes aventar los ingredientes por separado y lo hace bien […] inténtalo así con un buen prompt». Luego: «documenta como regla eso de las miniaturas y que sea igual para los otros canales».

1. **Ninguna miniatura se pide a Flow solo con texto.** Siempre lleva de 2 a 4 ingredientes reales, subidos SUELTOS (un archivo por cosa): **escenario** (cuadro de una toma Atlas 3D del video o captura del juego), **personaje** (modelo real de cuerpo ENTERO sobre fondo gris liso) y **objetos** (recorte real).
2. **De dónde sale cada ingrediente según el canal:** juegos (Warcraft, Tamriel, Yermo, Runa, CoD, Gaming, LoL, Minecraft) = Atlas 3D, modelos extraídos y capturas del MISMO juego; historia, ciencia, marcas, IA y cohetes = foto real con licencia o del dominio público y piezas del propio video; canales dibujados (Kuriox, Cronopapel, Amaya, Plastitube, Wild Next Door) = cuadros y personajes de SU video, para que la miniatura sea del mismo mundo. NFL: sin metraje ni logos (§C14), con el campo y las fichas del kit.
3. **El prompt dice el papel de cada imagen** («image 1 = SETTING, image 2 = MAIN CHARACTER, image 3 = …»), que se conserven modelo, cara y colores, el acabado del canal (en juegos: «in-game screenshot look; NOT painting, NOT Pixar, NOT CGI») y **cómo se apoya cada cosa** (de pie en el agua con espuma, sobre la arena, sombra de contacto).
4. **No componer la escena a mano para que Flow la «pula»:** copia los errores del montaje (el gigante quedó enterrado en la arena). La escena la arma Flow; el logo real sí se pega al final con PIL.
5. **Antes de ponerla se compara con el ingrediente:** mismo personaje, nada enterrado ni flotando, texto exacto, nada en la esquina del reloj. Si parece «de IA», se repite.
6. **Idiomas:** en la misma imagen, Editar «Change ONLY the text, keep absolutely everything else identical»; si el nombre oficial no se encuentra en ese idioma, no se inventa (se dice «el gigante»).

Ejemplo y prompt completo: `videos/wow_premios_viaje/prompt_miniatura.md` § v2. Suma a §R14, §R70 y §R76.

### R86 · PRUEBA A/B DE MINIATURA CON EL ATLAS 3D A LA VISTA (26-dic-2026, todos los canales con Atlas)

Edson: «para los videos que se publiquen hagamos prueba ab donde incluyamos al menos en 1 un miniatura de esas nuevas que hemos hecho donde sale el atlas 3d» · «aplica para todos los canales […] que usen atlas 3d» · «despues de 1 semana vemos que miniaturas que tipo funcionan mas».

1. **Cada video que se publique en un canal con Atlas lleva prueba A/B de miniatura en Studio** (2 o 3): la normal del canal + al menos UNA donde se vea el Atlas (mapa del juego acostado, losa que se levanta y un personaje u objeto enorme encima). La normal entra siempre, para poder comparar tipos.
2. Se arma con el video subido en privado, antes de que salga; se comprueba al recargar y otra vez el día de salida. Mientras corre no se cambia la miniatura principal ni se corre `yt aplicar`; si el video se resube, se rearma.
3. Cada prueba tiene su fila en `docs/pruebas_ab_miniaturas.md` (receta, tabla y cómo se lee). **Primera lectura: 2-ene-2027**, y luego cada semana en «buenos días».
4. Canales sin Atlas (Kuriox, Cronopapel, Amaya…): no aplica. Suma a §R14, §R76 y §R85.

### R87 · ESCENARIO COMPLETO, NADA HUECO, NADA CONGELADO, NADIE ATRAVIESA NADA (27-dic-2026, todos los canales con Atlas 3D)

Edson, al ver el borrador de `novela_vancleef`: «Hay errores a veces en las animaciones, sobre todo cuando caminan, como que a veces pasan arriba de una caja o atraviesan una caja» · «se ven muy vacíos los fondos […] se ve cielo al fondo y quedaría mejor con montañas» · «no quiero escenarios vacíos» · «la entrada de las minas de la muerte, que es como un granero. Está mal» · «Los hipogrifos están mal posicionados […] congelados, como si nada más hubieras puesto el modelo» · «documentalos en el manual, en el kit, para que ya no vuelvan a ocurrir». Cuadros de ejemplo de lo que NO se acepta: `docs/img_asi_no_sopa.jpg` y `docs/img_asi_no_minas.jpg`.

1. **Fondo lleno en TODOS los ángulos.** Detrás del lugar va el terreno real de esa zona del juego: tres distancias (cerca: utilería; en medio: árboles, casas, cercas; lejos: cerros o montañas con neblina). El cielo se ve por ENCIMA de algo, nunca pegado al borde del piso, de una muralla o de una cubierta. También cuenta lo que se ve por puertas, ventanas y huecos.
2. **Lo cerrado se cierra.** Una cueva tiene roca detrás y arriba, con relieve, textura nítida y luz que la roce. Una pared lisa, borrosa y azul se lee como cielo de tormenta aunque sea roca. Si hay salida al mar: agua, horizonte y borde de roca.
3. **Ningún edificio hueco.** Si la puerta está abierta, adentro hay interior: piso, paredes, techo, fondo oscuro, y lo que la historia dice que hay ahí (la bajada a la mina). Antes de armar un lugar conocido se mira cómo es en el juego y se compara lado a lado.
4. **Nada vivo congelado.** Toda criatura, animal o persona de fondo lleva su animación de reposo, desfasada de las demás y en una pose lógica (un grifo en su percha, con las alas plegadas). Fuego con llama y humo; comida caliente con vapor; telas y banderas con aire. Si no se puede animar, no entra en cuadro.
5. **Nadie atraviesa ni pisa objetos.** Cada ruta se comprueba cuadro por cuadro contra cajas, barriles, mesas, vigas, rampas y otros personajes, con los pies en el suelo. Se rodea el objeto o se mueve el objeto.
6. **Cuerpos bien animados** (Edson: «ahí el brazo de Van Cleef […] hay que cuidarlas bien las animaciones de los personajes»; `docs/img_asi_no_brazo.jpg`: el brazo quedó doblado detrás de la espalda y parecía manco). En cada gesto se ven los dos brazos, o los tapa algo lógico; codos, muñecas y hombros en su rango; ninguna mano en garra ni metida en el torso; sentarse y levantarse sin saltos. Cada gesto se mira en una tira de 6-8 cuadros por segundo desde la cámara del plano: un cuadro suelto no enseña el movimiento.
7. **Ropa completa por todos lados:** delantal, falda y capa se miran también por detrás.
8. **Se revisa por ESCENARIO antes que por toma:** un cuadro real mirando a cada lado que la cámara vaya a usar (delante, atrás, izquierda, derecha y arriba). Sin ese visto bueno no se dirigen las tomas: corregir el fondo después obliga a renderizar todo de nuevo (pasó con las ocho escenas de `novela_vancleef`).

**Enmienda del 28-dic-2026 (kit de Nadie Lee la Misión, toda escena):** Edson, al ver el bosque de la prueba cómica: «los fondos no me gustan que estén vacíos, mira, se ve el cielo, no debería verse así en ninguna escena». En ese canal el cielo tampoco se ve entre los troncos ni por encima de la loma: el fondo se cierra con bosque, cerro o construcciones y se mide con `nucleo/atlas3d/hueco_cielo.py` (tope 3 % del cuadro) antes de renderizar. Ejemplo de lo que NO: `docs/img_asi_no_cielo.jpg`.

El revisor aparte (`docs/revisor_atlas.md`) lo busca en cada cuadro; un solo caso = ✗. Receta: `docs/atlas3d_capas.md` §15.5. Suma a §R73 y §R78.

### R88 · TODO VIDEO VA AL CARRUSEL (28-dic-2026, TODAS las sesiones de video, cualquier proyecto)

Edson: «Pon una regla general y permanente en la fábrica: cada video que produzcamos, no importa el proyecto ni de qué sea, tiene que ir al Carrusel, para ir viendo qué se está haciendo. Que la sigan todas las sesiones de video».

1. **Qué cuenta:** videos de canal, pruebas y experimentos, lecciones y ejemplos del curso, novelas, anuncios, reels de Juchipila, muestras de regalo de Click and Business, trabajos del Ajolote. Ser prueba o no tener canal ya no es motivo para quedar fuera (cambia el criterio del 18-dic: las carpetas con `_` ya entran).
2. **Entra solo** (`carrusel.solos()`): toda carpeta de `videos/` o de `C:\CNB\videos\` con imágenes o video nuevos. Se queda 3 días desde su último archivo si sigue en obra y 24 h si ya terminó; después sigue en *Explorar* si tiene `guion.py` o `ESTADO.md`. Lo descargado (`medios/`, `clips/`, `recursos/`…) no cuenta como avance. Lo publicado pasa a «Lo que salió hoy».
3. **Lo que hace cada sesión:** producir en `videos/<v>/` y crear `ESTADO.md` con el título en la primera línea («# Título — ESTADO»). Si el video vive en otra carpeta, al empezar: `python fab.py carrusel agregar <ruta> --titulo "…" --canal "…" --etapa "…" --progreso 40`. El mismo comando sobre una carpeta de `videos/` le pone nombre y etapa propios.
4. **En pausa:** se escribe «EN PAUSA» en su `ESTADO.md` y así sale en el Carrusel. Verlo ahí NO es permiso para reanudarlo.
5. **Sacar uno:** `python fab.py carrusel sacar <v>`, solo si Edson lo pide; no borra archivos. (`quitar` es otra cosa: cierra el carrusel de la tele.)
6. **No cambia:** nada se abre solo en su tele, nada va por Rayo sin que lo pida (§R67) y lo privado (§R68, §C19, §C21) sigue sin publicarse: el Carrusel es solo para él.

### R89 · LAS MINIATURAS SE SUBEN SIN PEDIR PERMISO (31-dic-2026, TODOS los canales y sesiones)
Edson: «creo que eso de mi permiso para miniaturas ya corre solo sin mi permiso, entonces mételo como regla: subir las miniaturas sin mi permiso».
- **Qué cubre:** la miniatura principal, las de cada idioma y las de la prueba A/B de NUESTROS videos, en la misma sesión en que se sube el video. Ya no se le pregunta «¿estás en la compu?» ni se juntan tandas para cuando esté.
- **Cómo:** solo con `file_upload` (receta en `docs/publicacion.md`): nombre del idioma → el ÚLTIMO `type="file"` → Actualizar → ver la miniatura en la tabla → `yt miniatura_idioma <id>`. El 31-dic entraron así 10 seguidas (Warcraft 7, Yermo 3).
- **Si la app llega a pedir el permiso y él no está:** se queda pendiente en `canales/miniaturas_idioma.json`, se sigue con lo demás y se reintenta después. Siguen prohibidos los atajos retirados el 18-dic (`window.name`, página local, parche de `click`).
- **No cubre** otros archivos (videos, pistas de audio) ni cambiar la miniatura de un video con una prueba A/B corriendo.

### R90 · CANALES BILINGÜES CON VOZ NUESTRA: ESPAÑOL ⇄ INGLÉS (31-dic-2026, TODOS los canales)
Edson: «poner una regla de que todos los canales que están en español, traducirlos al inglés con nuestra voz profesional y obviamente ya con su miniatura y todo… que los canales se conviertan automáticamente en bilingüe» y «lo mismo para los canales que son en inglés… traducirlos al español con voz profesional».
- **Qué:** todo video LARGO nuevo sale con dos voces nuestras de ElevenLabs: la original y la otra (español → inglés; inglés → español), más título, descripción y miniatura de ese idioma (§R70). El doblaje automático de YouTube queda solo para los demás idiomas. Shorts: también si el canal los hace.
- **Cómo:** `python nucleo/doblaje.py <v> en|es preparar` → traducir `doblaje_<id>/original.json` a `textos.json` (en el hilo o un agente Opus; nombres OFICIALES del juego en ese idioma, comprobados en su fuente; frase a la medida de su `hueco`, chiste adaptado y no literal) → `gen` → `ajustar` (sin «NO CABE») → tras la mezcla original, en `turno.py`: `mezclar` → `salida/audio_<id>.m4a`. Se hace con los tiempos ya finales (después de `tiempo`).
- **Comprobar:** Whisper/`idioma_voz` en el idioma nuevo, nombres propios, y que las citas y sonidos que la voz manda escuchar se oigan.
- **Subir:** Studio > Idiomas > la fila del idioma (código exacto: `en-US` si así la trae el canal) > Audio > Publicar > **Actualizar**, ANTES de que salga el video; comprobar al recargar «Procesando…» o «Publicados». Pista y miniatura van con esta regla, sin preguntarle. Solo con `file_upload`; si la app pide permiso y él no está, queda pendiente.
- **★ La nuestra SIEMPRE y la automática de YouTube FUERA (1-ene-2027, TODOS los canales con voz en español o inglés):** Edson: «siempre debe de tener la traducción en español, y quitarle la voz en español que genera YouTube. Lo mismo con los demás canales que usen traducción al español y al inglés». YouTube la pone en OTRA fila («Español (Estados Unidos)» o «Inglés (Estados Unidos)») y quedan dos voces del mismo idioma. Cómo: Studio > Idiomas > primero abrir la fila nuestra y ver Audio «Subida · Publicada»; luego la fila que dice «Doblaje automático» > ⋮ > **Dejar de publicar** > **Actualizar** > recargar y ver «Borrador» (se puede volver a publicar; no usar «Eliminar»). Si la nuestra no está publicada, primero se sube. El doblaje automático tarda horas en salir: se revisa al subir y OTRA VEZ cuando el video ya es público. Los demás idiomas automáticos no se tocan. El 1-ene se revisaron los 9 videos con dos voces: sobraba en `Dcy4LaQz3fY`, `WQ96I1L6Hck` y `Wj0mCMm_XLA`.
- **Voz:** la misma del canal (`VOZ_DOBLAJE = {"en": "<id>"}` en el guion si se elige otra). Nadie Lee la Misión: cada personaje con su propia voz también en el otro idioma.
- **Costo medido:** ~0,22 créditos por letra → 2 100-3 100 créditos por video (≈ 0,40-0,57 US$ a 1,82 US$ por 10 000). Los cinco que monetizan: ≈ 45 videos al mes ≈ 120 000 créditos ≈ 22 US$. Si el saldo no alcanza para todo, primero la voz ORIGINAL de cada video y luego el inglés de los que monetizan.
- **Por qué:** del 1 al 28-dic los países de habla inglesa dieron el 2,6 % de las vistas y el 16 % del dinero de los cinco que monetizan (139 de 873 US$; 3 a 6 US$ por mil vistas contra 0,20-1,08 del público hispano). Un doblaje se paga con ~110-190 vistas de esos países.
- **Límite conocido:** los letreros siguen en el idioma original. Medir a 30 días vistas e ingresos de US/GB/CA/AU por canal contra diciembre (Warcraft 6 566 · Yermo 6 450 · Tamriel 4 475 · Runa 8 804 · Expediente 141 2 365).
- **Aparte:** Gaia Eterna (voz de Zyanya) y Amaya Vibes, cuando su dueña lo diga. Lo ya publicado no se dobla salvo que él lo pida. Reels de Facebook, no.

### R91 · DURACIÓN MÍNIMA DE 20 MINUTOS EN LOS QUE MONETIZAN (1-ene-2027, lo pidió Edson)
- **Regla:** Warcraft 20-28 min (piso 20) · Tamriel 20-22 · Runa Caída 20-25 · Radio Yermo 20-25 · Expediente 141: prueba de 20 min en los próximos dos videos y se compara. Rige desde el siguiente guion NUEVO; lo ya grabado no se alarga. Las «Duración: 12-18 min» escritas antes en `canales/formula/` quedan sin efecto.
- **Canales que aún no monetizan** (Full Loot Stories, Mapped in Blocks) no cambian; Nadie Lee la Misión dura lo que pida el capítulo.
- **Por qué (YouTube Analytics, publicados desde el 1-oct, US$ por mil vistas, mediana):** Warcraft 12-16 min 0,6 (n = 12) · 20-25 min 1,0 (n = 6) · más de 25 min 1,6 (n = 13); Tamriel 12-16 min 0,6 · 16-25 min 1,0; Runa 16-20 min 0,5 · 20-25 min 0,7 · más de 25 min 1,3; Yermo 12-16 min 0,3 · 20-25 min 0,8. Las vistas medianas no bajan al alargar (Warcraft 8 484 → 15 494; Tamriel 16 114 → 21 910). Es correlación: influyen tema, mes y país.
- **Cómo se alarga:** con más puestos o una historia más por puesto, NUNCA con relleno, resúmenes ni frases estiradas. Si los clips buenos no alcanzan para 20 min, se cambia de tema o se recorre la fecha.
- **Medir:** a los 14 días, dinero por mil vistas y % visto contra los de 12-16 min; si el % visto cae más de 6 puntos, se revisa.

### R92 · CLIPS NÍTIDOS: NADA DE FOTOS EN LUGAR DE VIDEO NI RECORTES INFLADOS (1-ene-2027, TODOS los canales)
- **Qué pasó:** `wow_atajos` salió con 39 % de fotos de wiki con acercamiento y 55 % de clips recortados y ampliados; Edson lo notó a simple vista. El `chequeo` lo dejó pasar porque todo archivo medía 1920×1080.
- **Regla:** foto con movimiento en lugar de clip ≤ 5 % de lo visible; recorte que deja menos de 800 líneas reales ≤ 25 %. El HUD del juego se queda (§R71 lo permite): se recorta solo para quitar cara, letreros o logos ajenos. Si YouTube no suelta los clips, se recorre la fecha o se cambia el puesto; no se tapa con fotos.
- **Candado:** `candados_entrega.nitidez` (en `chequeo`, `verificar` y `yt subir`). Solo mide los videos que guardan `_corte` en `fuentes.json`. Si los recortes son primeros planos de diálogo para dejar fuera los subtítulos (Fallout), se miran en hoja y se anota en `ESTADO.md` «recortes revisados ✔: motivo»; las fotos no tienen excepción.

### R93 · BANCO DE CLIPS POR CANAL (1-ene-2027, lo pidió Edson, TODOS los canales)
- **Qué pasó:** `buenosdias` borraba solo los clips (`medios/`, `bodega/`) de cada video a los 2 días de publicado; se perdieron los de ~20 videos entre el 24-dic y el 1-ene. Edson: «se está guardando un banco de clips, ¿verdad? […] podían servir para futuros videos».
- **Regla:** los clips no se borran. `fab.py banco guardar` los copia a `X:\BancoClips\<canal>\<video>\` (tramo = pedazo entero; montado = ya en el video) y los apunta en `nucleo/datos/banco_clips/<alias>.json`; lo corre cada «buenos días» antes de limpiar.
- **Antes de bajar nada de YouTube:** `fab.py banco buscar <texto> --canal <alias>`; con `--todo` salen también los borrados con su video y segundo, para volver a bajarlos.
- **Al reutilizar:** con medida (§R28), gameplay puro (§R71) y nitidez (§R92).
- **Dónde:** X: (interno, sano). Edson pidió E:, pero E: sigue con errores (23 y 29-dic; el 31-dic Windows pide CHKDSK): nada ahí hasta repararlo con su sí; para cambiar de lugar, `FAB_BANCO`.

### R94 · SIN TRANSICIÓN ENTRE PEDAZOS DEL MISMO VIDEO (1-ene-2027, corrección de Edson, TODOS los canales SECUENCIA)
- **Qué dijo:** «esas transiciones se ven mal cuando transiciones al mismo video se ve raro y lo he visto en otros videos» (captura de `tes_desaparecidos`, Glover Mallory empujándose a sí mismo).
- **Causa:** `asignar_clips.py` mete el clip siguiente en los 0,4 s de cola del bloque y el motor lo empujaba contra sí mismo; pasaba en 82-100 % de los cambios de bloque (92 de 110 en `tes_desaparecidos`, 131 de 131 en `fo_misiones_crueles`).
- **Regla:** mismo video a los dos lados = corte directo; el empuje queda solo entre videos distintos. Lo hace solo `secuencia.misma_fuente` (lee `_corte` de `fuentes.json`); `medios/` puestos a mano necesitan su renglón en `fuentes.json`.

### R95 · EL MISMO CLIP NO VUELVE A SALIR EN TODO EL VIDEO (1-ene-2027, corrección de Edson, TODOS los canales SECUENCIA)
Edson, viendo `wow_atajos`: «ese clip en el de atajos se repite un montón de veces en todo el video». Un cazador en Loch Modan, usado de relleno en
los agradecimientos, salía en 26 planos (61 s) repartidos en 8 momentos; los controles solo miraban la repetición DENTRO de cada frase.
- Cada tramo de clip sale UNA vez en todo el video. Un video de relleno no vuelve en 5 o más momentos separados: se reparte entre varios videos.
- Si un video ES el tema de varios puestos (Gideon en su despacho), se usan segundos distintos y se anota «clips repetidos revisados ✔: motivo» en `ESTADO.md`.
- Personaje en tarjeta: el clip de atrás también lo enseña EN EL JUEGO (Franclorn Forjador, 6:12), para quien no lo ubica por el retrato.
- Candado: `candados_entrega.repetidos_clip` (en `chequeo`, `verificar` y `yt subir`); lo que tapa una toma del Atlas no cuenta.

