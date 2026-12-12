# Super Mario 64: 12 cosas que Nintendo ELIMINÓ — ESTADO
<!-- Máx. 60 líneas. Las 4 primeras viñetas las lee `python fab.py estado`. Actualízalo al terminar cada sesión. -->
- canal: cronicas_gaming (ATRASADO 6 d el 9-dic) · hueco meta jue 10-dic 10:00 CDMX (antes 18:05; el usuario la cambió el 9-dic 22:55) = 2026-12-11T00:05:00Z (o el primero libre tras el MASTER)
- estilo: secuencia_yt + kit translúcido con la interfaz de Mario 64 (receta `videos/oot_mitos_reales/`) · voz Carlos Aguilar `8MeTTgXVwMEhRVfblXOj` · OST oficial de Mario 64 → doc: docs/estilo_secuencia_yt.md § Crónicas del gaming
- etapa: ✅ SUBIDO privado y PROGRAMADO jue 10-dic 10:00 CDMX (antes 18:05; el usuario la cambió el 9-dic 22:55) (2026-12-11T00:05Z) — https://youtu.be/xglzQBhI0tI (MASTER 10:12, −14 LUFS, verificar OK)
- siguiente: A/B de miniatura corriendo desde el 12-dic (ver En curso) · antes: miniatura FINAL = fondo y textos de Flow (llave «BORRADO») + Mario oficial pegado por código (`miniatura_flow/con_mario.py`; Flow rechazó a Mario 6 veces, también como ingrediente), aplicada 9-dic ~22:45 · medir a 7 días contra la hipótesis

## Por qué este video (9-dic, RGC §R45; ELEGIDO POR CLAUDE: el usuario salió y lo dejó a cargo, §R66)
- Fórmula del 9-dic en `canales/formula/cronicas_gaming.md`: tema 1 ★. Nuestro «Lo que Nintendo ELIMINÓ del REMAKE» ×12,4 (formato) + Mario 64 ×1,5 (juego con público); fuera Snepy ×6,58/×4,53 (juego), Robe MITOS ×4,03 y Short Nachotaro «Nintendo BORRÓ esta estrella» ×3,5 (ángulo).
- Variable que cambia: el juego. Duración 10-11 min. Veredicto/sello por puesto. Título 40-55 c.
- CANDADO: 12 puntos limpios con fuente (tcrf/mariowiki), filtro «¿lo sabía el jugador normal?» y NADA de lo que dijo la voz en `mario64_secretos` (Luigi/«L is real», «So long King Bowser», enemigos borrados, Shoshinkai 32→15, primer prototipo, voz de Mario). Libres: Wario Apparition, estrella 121, interfaz beta. Si no hay 12 → 10; si no hay 10 → tema 2 (SNES niveles secretos).
- Hipótesis a 7 días: ≥ ×3 la mediana (≥ 471 vistas), ≥ 40 % visto, ≥ 70 % de Inicio.

## Comentarios (R18/R46/R50; leídos 9-dic: 4 en 21 d, 0 nuevos)
- Gracias: @Cristopher-t4k4p 29-nov (pide más secretos y Rare → broma amable a su favor) · @carlosodd23 29-nov (Klungo cambia según el archivo de guardado; comprobar en fuente). Pegatinas `pegatinas/com_*.png` hechas HOY (caducaban el 9-dic).
- Sin críticas reales: no se inventan; tramo ≤ 25 s. FUERA: @antilopezmexicanos (ya usado 3 veces), @jhunoadguerrero-ilusionista (usado).

## Animaciones nuevas (§R48, ya en el kit `nucleo/mg_mario64.py`)
- `sello` (BORRADO / QUEDA EN EL CÓDIGO / VOLVIÓ, sello de tinta por puesto) · `codigo` (panel de código con nombres internos reales de TCRF, resaltado y cursor; japonés con MS Gothic) · `hud_llave` (el ícono de la llave por región: Japón / Europa Ü / EE. UU. garabato).

## Lecciones (9-dic)
- `final` necesita `mezcla` antes (doc produccion_rapida §6 corregida). · Proyecto nuevo de Flow arranca en 1:1: poner 16:9 antes del primer prompt. · Flow (2.1 y 3) rechaza por «políticas» miniaturas de Mario con artes oficiales y también con solo capturas: probar ingredientes de i.ytimg.com o sin personajes. · Clips del NSO de Ninbanyan: las entradas a nivel tienen ~0,5 s de negro: mirarlas con blackdetect al elegir el segundo.

## Sesiones
- alias: mario 64 eliminado, lo que nintendo eliminó de mario 64
- UNA sesión directo al MASTER (R03), en el hilo del 9-dic.

## En curso (checkpoint; docs/sesiones.md §6)
- 12-dic 07:50 ✔ EMPAQUE NUEVO (CTR 1,0 % con 6,6 mil impresiones y 141 vistas a 2 días): título → «Mario 64 escondía 12 cosas que NUNCA viste» (42 c, §R08) y prueba A/B de Studio «Solo miniatura» EN CURSO con 3 de Flow SIN personajes (el filtro sigue tumbando a Mario): `miniatura_ab/ab_1_pastel.jpg` «ERA UN NIVEL», `ab_2_codigo.jpg` castillo «EN EL CÓDIGO», `ab_3_fuego.jpg` «TENÍA FUEGO» (prompts en prompt_miniatura.md § 12-dic). La de la llave con Mario quedó fuera de la prueba. Idiomas: solo audio doblado (en-US/pt-BR/ar publicados, id/ru fallidos); ninguna miniatura por idioma subida → pendiente §R70 cuando gane una (llevan texto: versión por idioma en Flow). Revisar el resultado del A/B en ~2 semanas en Studio > Experimentos A/B.
- 9-dic 21:00 ◐ voz 75/75 (com2_1 partida en dos: 14 s = tope) · idioma OK · tiempo 10:12 · 71 beats · plan_clips.py por FRASE
  (+ POR_BEAT tras mirar `previews/medios_*.jpg`: 12 clips cambiados por texto ajeno, iQue/64DD, conejo, Koopa, §R28) ·
  71/71 clips · OST `audio/musica.wav` · efectos.py 109 FX (0 anclas rotas, sin huecos > 8 s) · promesas.md 60 ✔ mirado
  (arreglos en el kit: Ü blanca con borde en `hud_llave`, japonés con MS Gothic en `codigo`) · SIGUE: chequeo → fx hoja →
  render MASTER (todo por turno.py).
- 9-dic 22:30 ◐ MASTER 1.ª pasada: `final` cayó sin `mezcla` (doc corregida) → mezcla −14 LUFS, voz +14,1 dB → MASTER 10:12 ·
  verificar: 2 negros de 0,5 s (entrada a nivel en scene-037/054 → clips adelantados, `video --rehacer 309-320 455-467`);
  franjas = marco dorado del pastel (válido); congelado 198 s = Mario quieto (válido) · ⛔ citas = falso positivo de «en
  japonés» → `_citas.py` (citas_audio.mp3 + Whisper) · miniatura: Flow rechazó 4 veces → PROVISIONAL `miniatura_provisional.py`;
  reintentar Flow el 10-dic antes de las 18:05 y `yt aplicar` (ver prompt_miniatura.md). En la fila: `_master3.log`.
- 9-dic 21:40 ◐ chequeo 0 ⛔ (avisos de texto = letreros del propio juego) · fx hoja 1-5 mirada: 2 choques arreglados (mapa
  del castillo pisaba al n.º 9; sello del 2 pisaba al n.º 1) · youtube.json + prompt_miniatura.md listos · RENDER MASTER en
  la fila (`_master.log`: fx --sin-montaje → video_paralelo --n 4 → final → verificar). SIGUE: hoja de detectores, Whisper de
  citas, miniatura Flow, `yt subir … --publicar 2026-12-11T00:05:00Z` (o el hueco libre).
- 9-dic 19:00 ◐ guion.py ✔ (19 escenas, 74 frases, 1 531 palabras ≈ 10,2 min; 12 puestos con sello BORRADO/QUEDA EN EL CÓDIGO/VOLVIÓ; datos cotejados en TCRF del scratchpad; Klungo: la wiki dice orden AL AZAR → así se cuenta) · `yt repetidos` OK · voz Carlos Aguilar 74/74 (1 937 créditos, saldo ≈ 34 358) · en la fila: seleccionar → idioma_voz → tiempo (`_sel.log`) · subagente Opus: `clips_catalogo.md` + `fuentes_clips.py` · pegatinas: 65 de mario64_secretos + 17 nuevas (hoja `previews/pegatinas_check.jpg` mirada; Ukiki = el de SM64) · **animaciones nuevas (§R48) en `nucleo/mg_mario64.py`: `sello(estado, sub)` (se estampa), `codigo(lineas, ruta, resalta)` (el código sobreviviente se teclea), `hud_llave()` (la textura de la llave en JP/EU/US)** — hojas `previews/m64_sello_*.jpg`, `m64_codigo.jpg`, `m64_llave.jpg` mirados.
- 9-dic 18:10 ✔ OST oficial: 21 pistas en audio/ost (`bajar_ost.py`; fuera las «Remastered» de Church of Kondo) · ayudantes copiados de mario64_secretos y oot_mitos_reales (armar_musica_ost.py aún con las SECCIONES viejas).
- 9-dic 17:45 ◐ `nuevo --yt` ✔ · pegatinas de los 2 comentarios ✔ · subagente Opus: 15 candidatos con fuente + material visual (respuesta al hilo).
- ⚠ ya subido: solo si el usuario lo pide (10-dic, regla §R69 «cada ítem muestra lo que se narra»): auditoría beat por beat en `docs/auditoria_r69_10dic.md` § mario64_eliminado: cambiar con `bajar <scene> --rehacer --url … --desde …` los beats donde no se ve el ítem nombrado.
- 12-dic ✔ Miniatura REHECHA entera en Flow («SIGUE AHÍ», cartucho + llave pixelándose) + en/pt/ar/id/ru en Studio; A/B de las 3 planas borrado (sin datos). Ver prompt_miniatura.md.
