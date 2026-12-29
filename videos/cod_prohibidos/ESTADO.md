# Los 20 lugares PROHIBIDOS de los Zombies de CoD — ESTADO
- canal: cronicas_cod (Expediente 141, 17.º largo) · meta: jue 31-dic-2026 13:04 CDMX (2026-12-31T19:04:00Z); si no llega bien, vie 1-ene
- estilo: secuencia_yt, copia del método de cod_perturbadores → doc: docs/estilo_secuencia_yt.md
- abierto por la sesión coordinadora local_b2947d08; avisarle solo en hitos

## Hecho
- Investigación ✔ (`investigacion.md`) · guion ✔ (2 199 palabras, `yt repetidos` corrido) · voz grabada ✔ (`voz/cands`, Damián, cuenta 4)
- Clips ubicados a ojo segundo por segundo ✔ → `_escribir_busquedas.py` (F por frase) · capturas 1080p (`_capturas.py`, `_recortes.py`) ✔
- Pegatinas y 10 tarjetas de comentario ✔ (`previews/pegatinas_check.jpg` mirada) · citas `sfx/cita_*.mp3` ✔ · `armar_musica_ost.py` ✔
- `efectos.py` escrito entero (127 piezas) y `fx --seco` ✔ con tiempo provisional (17 frases con palabras repartidas a ojo hasta que pase `seleccionar`)
- Miniaturas ✔ en `salida/`: normal, A1 «La Tierra es plana», A2 «¿Quién es?» y en/pt/id/ru/ar (Flow, cuenta Edsonxn) · `_youtube_json.py` ✔ con datos de este video
- `idioma_voz` ✔: 4 avisos falsos (frase en inglés «Teddy is a liar», apellidos, dos con p baja): se aceptan

## Animaciones nuevas (§R48, en nucleo/mg_cod.py sección 29-dic)
1. `limite` = «REGRESA AL ÁREA DE COMBATE» con cuenta atrás (gancho y Town) · 2. `atraviesa` = la pared se vuelve malla y se cruza (Five ×2, Mob)
3. `corte` = capas del suelo con sonda (Verrückt, Die Rise) · 4. `acceso` = lector de tarjeta que te niega la entrada (Shadows, Monty)

## Decisiones sin el usuario (§R79)
- SIN toma Atlas 3D dentro del video: en este canal no hay piso (tope 10 %), la fila de GPU está larga y ya hay cuadros reales de Kino desde el aire. La miniatura A/B sí lleva «Atlas a la vista».
- Orden distinto al de investigacion.md (gancho y n.º 1 = la celda de Mob). Osito de Der Riese y «Teddy is a liar» van en un solo puesto (12), con la cita de Richtofen.
- Citas de los susurros de Verrückt descartadas (casi inaudibles). Avogadro: dos tramos del mismo audio unidos.
- Queja de «voz IA» de un comentarista: no se contesta sola, se le cuenta a Edson.

## En curso
- **29-dic 13:20 (lo más reciente): MASTER v2 ✔** (942,9 s, −14,27 LUFS, `verificar` y `chequeo` sin fallos; tramos corregidos mirados 1 cuadro/s). `youtube.json` con en, en-US, pt-BR, id, ru, ar. ✔ SUBIDO y PROGRAMADO jue 31-dic 13:04 CDMX: https://youtu.be/Vt3DPRDCxMg (NO volver a subir). ✔ Studio completo y comprobado al recargar (13:55): anuncios + mid-roll + cuestionario (Violencia 1.ª, Desagradable 1.ª → «Adecuado para anuncios»), sin avisos, 6 miniaturas por idioma, pantalla final 15:29-15:42 (SIN RESOLVER + Suscribirse), A/B guardada («empezará cuando cumpla los requisitos» = al salir público). Mientras corra: no cambiar la miniatura ni correr `yt aplicar`.
- **PENDIENTE jue 31-dic 13:04, al salir público:** (1) comentario fijado: «Vamos 1 310 en el expediente y la meta son 2 000. ¿A cuál de los 20 te habrías metido? Pon tu número: los mejores salen en el siguiente. (Y si alguien sabe quién es el zombi sin cabeza de Kino, que confiese.)» — releer la cifra ese día; (2) que la A/B diga «En curso»; (3) leer H-29dic el 7-ene.
- **29-dic 13:05 (lo más reciente): revisor aparte (Opus) del MASTER v1 → 15 hallazgos; corregidos 14** (el 15.º, cruces de hierro de Gorod Krovi/Eisendrache/Origins, se deja: no son símbolos prohibidos). Clips recompuestos con `_arregla_master.py` (originales en `medios/_orig/`): 014 buzón de Hoggatt, 098 interior real de la casa de Monty, 101/102 cuarto vacío, 133/134/138 Kino BO3 sin estandartes con águila, 135-137 el zombi sin cabeza entero, 085 aclarado. Letreros movidos para no tapar lo que se enseña; meta 689 = 689. Efectos v1 en `_log/efectos_v1.py`.
- **◐ En fila (`_log/master2.log`):** `fx` → `mezcla` → `rehacer_tramos` (18 rangos) → `final` → `verificar` → citas → `chequeo`. **Sigue:** mirar los tramos rehechos → `_youtube_json.py` → subir y Studio.
- **29-dic 12:40 (lo más reciente): MASTER v1 ✔** (942,9 s, −14,27 LUFS, `verificar` sin negros/congelados/franjas; citas oídas en la mezcla). Visto entero cada 2 s (`previews/master/`). Por corregir por tramos (`nucleo/rehacer_tramos.py`, en turno): 105/108 contador de FPS, 109 mensaje de Steam (recortes ya en `guion.py`), rótulo encimado del abanico 454-460 (ya en `efectos.py`). Esperando la lista del revisor aparte para rehacer todo junto. `youtube.json` ✔ (capítulos reales).
- **29-dic 12:00:** `chequeo` ✔ (candados OK, repetidos 0, texto quemado = solo HUD del juego, 105 y 120 eran capturas quietas → acercamiento lento). Idioma: `p01_1`, `p19_1`, `p20_1` = falsas alarmas (transcripción exacta en español); `p12_2` decía «Teddy is a liar» en inglés → reescrita en español y regrabada (el letrero en inglés queda en pantalla).
- **◐ En fila (`_log/master.log`):** voz → tiempo → música → `fx` → `mezcla` → citas → `video_paralelo --n 4` (reanudable) → `final` → `verificar`. **Sigue:** ver MASTER completo → `_youtube_json.py` → subir y Studio.
- **29-dic 11:50 (lo más reciente):** voz 110/110, total 942,9 s, 151 beats; `fx hoja` mirada entera y corregida (sellos dentro del cuadro, Monty con cara, placas detrás de marcadores y del título del carrusel, chapas legibles, pantallas de carga sin letras cortadas, cierre 151 @4343); música rehecha; `luz` 0 oscuros; 1 310 subs releídos.
- **◐ En fila (`_log/audio.log`):** `fx --sin-montaje` → `mezcla` → `_citas_mezcla.py` → `chequeo`. **Sigue:** `video` → `final` → `verificar` → ver MASTER → subir.
- **29-dic 10:50 (lo más reciente):** comentario del p11 = @kughar5667 (sale @Insurgent1999 por §R46-3), frase `p11_4` regrabada, tarjeta y pegatinas `cara_motd`/`nero` puestas. ✔ 151 clips, aclarados (`_aclara.py`), 057/062 en lento (`_lentos.py`), 128 = periódico + ventana (`_ventana128.py`, NO volver a correr), 031/128/129 cambiados; mapas con riesgo mirados a 3 cuadros/s sin símbolos; `promesas.md` + hoja ✔.
- **◐ En fila de la máquina:** seleccionar → tiempo → reajustar → bajar 69,70 → `fx hoja` (`_log/hoja.log`). **Sigue:** mirar la hoja → `python armar_musica_ost.py` → `fx --sin-montaje` → `mezcla` → `_citas_mezcla.py` → `yt repetidos` → `chequeo` → `python nucleo/mg_expediente.py luz cod_prohibidos` → `video` → `final` → `verificar` → subir.
- ✔ 151 clips bajados y mirados; 36 cambiados de segundo en `FIJO` (`_escribir_busquedas.py`) → bajando con `_bajar2.log`; faltan 53 y 57 (`bajar 53,57 --rehacer`) y `_compuestos.py` (003 = torre + gusanos).
- ✔ `recorte_por` lleno (60 clips). ✔ Kino/Der Riese/Verrückt mirados a 3 cuadros/s con `_tres_fps.py`: sin símbolos; los rebajados (24, 26, 28, 55, 56, 62) se vuelven a mirar.
- En la fila de GPU: `seleccionar` (`_sel3.log`) con las tomas nuevas de intro_0, p15_3 y p19_3 → `tiempo` → `reajustar` (nunca `beats`; tienen que seguir siendo 151).
- Siguiente: `_aclara.py` → `fx --seco` y `fx hoja` → `_promesas.py` (82 promesas ya listadas) → música y mezcla → chequeo → luz → video

## Sesiones
- 29-dic: sesión Tlacuache «cod_prohibidos»: de la investigación al video PROGRAMADO (`Vt3DPRDCxMg`). Solo falta lo del jue 31-dic al salir público (ver «PENDIENTE» arriba). Retomar: «continúa el video cod_prohibidos»
