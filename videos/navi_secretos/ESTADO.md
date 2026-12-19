# NAVI: 10 secretos que Zelda NUNCA te contó — ESTADO
<!-- Máx. 60 líneas. Las 4 primeras viñetas las lee `python fab.py estado`. Actualízalo al terminar cada sesión. -->
- canal: cronicas_gaming · hueco: sáb 19-dic 10:00 CDMX = 2026-12-19T16:00:00Z (si no llega, el siguiente libre a las 10:00)
- estilo: secuencia_yt + kit translúcido de Ocarina (`nucleo/mg_oot.py`, receta `videos/oot_borro/`) · voz Carlos Aguilar `8MeTTgXVwMEhRVfblXOj` · OST oficial de Ocarina → doc: docs/estilo_secuencia_yt.md § Crónicas del gaming
- etapa: guion ✔ (11 escenas, 63 frases, 1 228 palabras ≈ 8 min) · voz en fila
- siguiente: turno voz → seleccionar → idioma_voz → tiempo (`_turno_voz.log`)

## Por qué este video (18-dic, RGC §R45; sin visto bueno §R79)
- Análisis §R77 `canales/analisis/cronicas_gaming/2026-12-18.md` + FÓRMULA VIGENTE 18-dic (`canales/formula/cronicas_gaming.md`): «navi zelda» + «navi ocarina of time» = 33 búsquedas en 90 d sin video nuestro; 12 MITOS ×6,7 (veredicto); fuera, Nachotaro «¿Por qué…?» ×7,8.
- Investigación: `investigacion.md` (subagente Opus, 20 candidatos con fuente; 10 elegidos). Lección aplicada: sin bloque de reglas tras el gancho.

## Decisiones sin el usuario (§R79)
- 18-dic Tema Navi (no «mitos del remake»): trae búsqueda y es el personaje que todos conocen; el remake queda como n.º 2 de la fórmula.
- 18-dic 10 puntos (título «10 secretos»), ~8 min en vez de 10-12: la curva castiga lo largo y lo técnico; C1+C2+C3 fundidos en el n.º 10.
- 18-dic n.º 1 (voz de 1998 en el remake) va A MEDIAS: Nintendo confirma «un actor de N64», que sea Navi/Mizuhashi solo lo dice la prensa/fans.
- 18-dic Comentarios: solo 1 usable (@GastonBerjano, 14-dic) → 1 tarjeta dentro del n.º 5; 0 críticas reales → ninguna (no se inventan).
- 18-dic p5_1 decía «…el punto más débil de Ocarina of Time»: `idioma_voz` lo oyó en inglés (p=0,77) → «…de todo el juego»; toma vieja a voz/_v1/.
- 18-dic 6 frases sin toma válida (Whisper oyó «Gilean», «estalla», «Nadie lo sabía»…) → regeneradas con semillas 5-8 (turno 3).
- 18-dic Miniatura: objeto (bola de luz con alas + goma gigante), «IBAN A BORRARLA» + sello «SECRETO»; gancho honesto = n.º 5 (Miyamoto la quería quitar). 5 idiomas con «Editar» (prompt_miniatura.md).
- 18-dic OST: Ganondorf Battle daba 403 con el formato por defecto → `-f "bestaudio/18/230/best"` sí baja.
- 18-dic §R17: los clips bajan SIN audio → el «¡Hey! ¡Escucha!» citado suena con el audio del juego (KN1WlLVoHSQ, Whisper «Hey! Listen!»), recortes sfx/navi_hey.mp3 y navi_listen.mp3, encimados en la cita (huecos de 0,4 s) y tras «los gritos de Navi en 1998». «Tetra con voz completa» queda sin oírse (el clip de Tetra's Trackers no trae audio); «nunca oíste», «ninguna fue ¡Hey!», «en voz alta» = avisos falsos del chequeo.
- 18-dic §R71: clip de Tetra's Trackers (NTR) con barra y panel naranja del streamer → recorte_por (0, .115, .34, 0) = solo la tele; recorte_por de todas las fuentes pasado de plan_clips a guion.py (borde N64, medallones de KH).
- 18-dic Detectores: congelados de 007 (texto del Árbol Deku) y 042-043 (prólogo de Majora en texto) = a propósito; negros de 020 (último segundo) y 057 (a media frase) → fuente movida (MMA 1143,5 · LPA 541).
- 18-dic §R72: caja de los Bombers arriba y solo en el beat 022 (el diálogo del clip va abajo); caja del manga y tarjetas Navi/Zelda arriba de los subtítulos del remake; audición n.º 1 subida; ficha «Meses buscándola» abajo del texto del prólogo; sello REAL del n.º 9 después de la tabla de colores; «1998 → 2026» → «De 1998 a 2026» (la fuente no trae la flecha).

## Animaciones nuevas (§R48) — nucleo/mg_oot.py, hojas previews/mg_*.jpg
- `kokiri_lejos`: hadas sobre el bosque a oscuras; al acercarse aparece cada Kokiri; Link SIN HADA (n.º 10).
- `navi_nombre`: «SISTEMA DE NAVEGACIÓN DE HADAS» tecleado → N-A-V-I saltan y forman NAVI; niña hada → bola de luz (n.º 10).
- `fijar_colores`: tabla del código, Navi se tiñe por objetivo (RGB); jefe = Keese «MISMO AMARILLO» (n.º 9).
- `audicion`: audición a ciegas, casillas «ACTOR ?» que se voltean «N64 · 1998», ondas 1998/2026 que se enciman (gancho y n.º 1).
- Reuso con cambio: `texto_beta` sin japonés como «caja» de diálogo (barca, Bombers, Ganondorf, manga).

## En curso (checkpoint; docs/sesiones.md §6)
- 18-dic ✔ TERMINADO: MASTER v2 (8:24 = 503,8 s, 1080p30) · verificar OK (CER 0,0017, desfase 0, candados OK) · citas «Hey! Listen!» 4/4 en la mezcla final (Whisper + correlación del sample ≥ 0,58; `previews/citas_audio.mp3`) · SUBIDO https://youtu.be/RGUmIxQ4hx8 privado, se publica sáb 19-dic 10:00 CDMX (16:00Z) · título/descripción en en-US, pt-BR, ar, id, ru · miniatura por idioma en Studio ✔ (5/5, `yt miniatura_idioma` sin pendientes) · registrado en `canales/cronicas_gaming.json` y BITACORA.
- Ajustes de la última pasada: p4_3 reescrita («Tu hada lo sabía»: Whisper oía «Nadie lo sabía») · pausas de 1,3 s en intro_0, p5_3 y p1_4 para que el grito de Navi no se encime con la voz · `sfx/navi_listen.mp3` salía MUDO (afade con `-ss` tras `-i` usa la marca original) → recortado con `-ss` antes de `-i` + `asetpts` · el grito tras «…en 1998» se ancla a la frase siguiente (Whisper cierra «1998» ~1 s antes de que acabe la voz).

## Sesiones
- 18-dic (sesión de Cuervo, «Dale, Gaming»): de la investigación al MASTER, subido y programado en una sola sesión.

## Lecciones (cierre)
- `tiempo` rehace `beats.json`: si los clips ya estaban fijados, mapear los cortes viejos al timeline nuevo palabra por palabra (no aceptar los beats nuevos).
- Ancla de sonido tras un número leído en palabras («1998»): Whisper da el fin de la palabra antes de tiempo → anclar a la frase siguiente con offset negativo.
- yt-dlp con 403: `-f "bestaudio/18/230/best"` y reintentos.
- ffmpeg: `-ss` antes de `-i` + `asetpts=PTS-STARTPTS` al recortar sfx con `afade` (si no, el fade cae en la marca original y el archivo sale mudo).

