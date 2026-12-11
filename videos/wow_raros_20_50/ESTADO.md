# 20 MOBS RAROS del 20 al 50 que DEBES cazar en WoW Forever — ESTADO
<!-- Máx. 60 líneas. Las 4 primeras viñetas las lee `python fab.py estado`. Actualízalo al terminar cada sesión. -->
- canal: cronicas_warcraft · **sáb 12-dic-2026 09:00 CDMX (2026-12-12T15:00:00Z)** = hueco del ciclo de 3 d tras oro_60 (9-dic) · Overgear: repesca del /9 (ver Decisiones)
- estilo: secuencia_yt v2 + Kit Atlas SOLO de gancho (≤ 30 %, cargado al inicio, RGC §R64) → docs/estilo_secuencia_yt.md · docs/estilo_atlas3d.md · estándar de oro_60 (RGC §R61)
- etapa: investigación (subagente Opus → `videos/_investigacion_wow_raros_20_50.md`)
- siguiente: guion.py en el hilo con la investigación → `yt repetidos` → voz (solo el Profeta)

## Sesiones
- alias: «el video de los raros», «mobs raros 20-50», «raros 20 al 50»
- vista previa: ninguna (directo al MASTER, R03)
- leer al empezar: este ESTADO.md · `videos/_investigacion_wow_raros_20_50.md` · `canales/formula/cronicas_warcraft.md` § FÓRMULA VIGENTE (9-dic) · guion de `wow_oro_60` (config de voz y clips vetados)

- ✔ 11-dic: §R70 miniaturas por idioma: youtube.json → idiomas en-US + pt-BR + ar (los que YouTube dobla en Warcraft; nombres de PNJ/zonas en inglés oficial); misma imagen sin texto para los 3 (`salida/miniatura_en.jpg` = `miniatura.jpg`). Tras `yt subir`: subir las 3 en Studio > Idiomas y `python fab.py yt miniatura_idioma <id>`.
## Decisiones del episodio
- 9-dic 22:40 el usuario eligió «Mobs raros 20-50» entre 3 temas (fórmula 9-dic: 20-50 ×6,5 vs 60 flojo; Kadrath objetos ×2,7; Uncas rares 89 mil).
- Formato: cuenta regresiva 20→1, cada raro con zona en el mapa original + ícono de aparición, ficha (nivel, élite) y tooltip Wowhead de su mejor botín. N.º 1 = el más valioso. Una sola voz: el Profeta.
- Overgear (decisión de Claude con datos, R66): /9 de oro_60 iba en 3,6 mil a ~10 h (meta 10 mil por integración) → este video lleva el MISMO enlace /9 (punto 1.8: suma vistas); 12-dic queda a 4 días del /10 (16-dic), fuera de la ventana de 2 días.
- Comentarios (≤ 10 días al 12-dic, ninguno usado): gracias @PsicRockoZombie (UgywniOrkcVDD-bjMu54AaABAg, «mucho por explorar…») · @mauricioramirez4705 (UgwszumJ_ehLAa_H9Z54AaABAg) · peticiones con broma amable @capi9410 (UgwAiEbXwu0qrp-51lx4AaABAg, «para nivel 30/40 para la montura») · @ramsessepulveda7711 (UgwLBYSIqGAZ03IIIL54AaABAg, guía de mago sin mazmorras) · @luisgerardovivancoanaya113 (UgwGT51QPfhopLzmJW94AaABAg, «nada con Warrior?») · @johnnyreyes5639 (Ugye-EbKch5zp9Hf7uh4AaABAg) · críticas con burla @Dwien-GG (Ugw3Xf4D1bjncX6I4394AaABAg, «los mejores no interesa compartirlos») · @srperiss (Ugz6Miw51mNBg2042aB4AaABAg, «Vaya mierda farmeos xdd») · @GamaLotfe (UgwGUu_hxCrtd_KftTZ4AaABAg, el oso con Fuego lunar: revisar el clip antes de usarlo).

## En curso (checkpoint)
- ◐ 10-dic ~08:30: ✅ investigación (`videos/_investigacion_wow_raros_20_50.md`, 28 candidatos; el subagente tardó ~9 h; Wowhead le puso verificación humana a las páginas de PNJ y no se saltó: datos de los tooltips) · ✅ **guion v1** (24 escenas, 140 frases, 3 382 palabras ≈ 22-24 min, solo el Profeta; Overgear /9 en la palabra 586 ≈ min 4; Panzatroz → Supervisor Rigger por falta de clip; 10 comentarios, `yt repetidos` OK tras cambiar @srperiss, ya usado en oro_60, por @schicksal912). Sin clip verificado: p16 Viejo Saltariscos y p8 Alma de Tanaris → modelo 3D/tooltip grande + clips de la zona. ⏳ `voz` (log `_voz.log` en E:). SIGUE: `seleccionar` + `idioma_voz` + `tiempo` (dentro de `turno.py`) → beats/busquedas con los clips de la investigación § 3 → bajar en segundo plano mientras se escriben efectos.
- ◐ 10-dic ~08:35: ✅ voz (4 081 créditos; saldo ≈ 26 mil) · ✅ seleccionar (25 frases con CER alto = falsas alarmas de Whisper por nombres y coordenadas en cifra, revisadas una a una → `CER_MAX_POR_FRASE` en guion.py) · ✅ idioma_voz (3 frases «sonaban a inglés» reescritas y regeneradas: overgear_2, p15_4, p5_5; tomas viejas en `voz/_v1_lang/`) · ✅ tiempo: **24:09** (1449 s, 96 BPM) · ✅ beats (169) + busquedas.json (clips fijos del raro con su segundo + búsquedas de zona; `_clips_por_escena.json`; 14 ids vetados por fecha < beta 15-may-2019, 2011 o WotLK añadidos a `evitar_videos`). Sin clip oficial: p15 Trepazoso (solo clips de su zona) y p12 Gólem de asedio. ⏳ `bajar -j 4` (log `_bajar.log` en E:). SIGUE: `medios` → hojas y vetos → efectos (mapas M + tooltips + tarjetas) + toma Atlas del gancho.
- **Plazo:** 12-dic 09:00 es apretado (~48 h). Si a las 20:00 del 11-dic no está el MASTER en marcha, mover a dom 13-dic 09:00 (la separación con el /10 del 16-dic sigue siendo de 3 días).

- ◐ 10-dic tarde: ✅ `bajar` (164/169; 5 fallos de ffmpeg + 3 de Escaldaron con `desde` dentro de la pelea 186-228 → re-bajando) · ✅ `nucleo/mg_botin.py` (probado en cuadro) · ✅ `fx_comun.py` (QUIEN de este video) · ✅ `efectos.py` (253 FX: barra 20→1, ficha + mapa M + tooltip real + bolsas por raro, Overgear de oro_60, conjunto y reloj en N.º 1) · ✅ `promesas.md` (0 FALTA) · retratos Forever: Mosh'gra = npc_140469 (classicplus); Escaldaron = ícono de su cabeza (sin ángulo bueno en clips; webthumb 9585 inservible) · ⏳ `medios` (log `_medios.log` en E:) · SIGUE: hojas y vetos → hoja de promesas → `fx hoja` → audio → chequeo → render.

- ◐ 10-dic ~09:10: hojas de medios revisadas (subagente Opus): 67 de 169 rechazados (23 = servidores privados 2017-19 con «Classic» en el título) → 38 ids a `evitar_videos` + **`fecha_min="20190515"` nuevo en `nucleo/secuencia_yt.py`** (fecha de subida con caché en `nucleo/datos/yt_fechas.json`) → ⏳ `bajar` de 64 escenas + `medios` (log `_bajar2.log`). ✅ música OST por zona (21 tramos, `musica_wow.py`; temas nuevos: Stormwind, Thousand Needles, Hinterlands) · ✅ SFX (sellos, monedas, misión/subasta del juego; 71 pistas) · ✅ youtube.json · ✅ prompt_miniatura.md · ✅ `fx hoja` (13 hojas; ⏳ revisión en subagente) · propuesta de sesión «Toma Atlas at_gancho» (task_093ced9b) esperando clic del usuario; sin ella el gancho va en 2D y `cuota.py` lo marcará.

- ◐ 10-dic ~09:40: revisión de `fx_02-13` (subagente Opus): 50 fallas arregladas (colores de sellos según el fondo, choques, mapas con título → estilo oro, nombres reales en mapas, Overgear sin tapar el logo, tarjetas a y=.33) · caras recortadas en `caras/` (Narillasanz, Jade, Cuorevaja, Humar con brillo) · promesas 0 FALTA · ⏳ `bajar` de 64 escenas (`_bajar2.log`).

- ◐ 10-dic ~09:50: 2.ª vuelta de clips: 42/64 pasan; 20 rehechos con longplays limpios por zona (philljj Classic 2020 Tanaris/Feralas/Hinterlands/Pantano, Haffernan Baldíos, Rajdal Trabalomas, Felagun Espolón); los de philljj traen un GIF de la rana René → recortados (crop 1440x810+480+0, zoom 1,33) · fx.wav + mezcla −14,2 LUFS · miniatura Flow lista (`salida/miniatura.jpg` + `_b`) · ⏳ chequeo + hoja de promesas (`_chequeo.log`).

- ◐ 10-dic ~10:45: chequeo OK (promesas, idioma, comentarios); 24 clips congelados/mapa quieto/«Blasted Lands» → longplays por zona (Tomosak Pantano, Quest Ambience Inhóspitas, Cozy Azeroth Mil Agujas, Checkpoint Humedales, tráiler oficial Forever para Claros del Río: sus rótulos son de Blizzard, se aceptan) · DECISIÓN (§R66, sin respuesta del usuario): gancho en 2D sin toma Atlas para llegar al 12-dic 09:00; la propuesta task_093ced9b queda para una versión futura · ⏳ render `video` + `final` + `verificar` (`_render.log`).

- ◐ 10-dic ~11:00: el usuario dijo «Sí, arráncala»: la toma Atlas at_gancho va en la sesión vinculada local_bf888845. El render 2D del MASTER sigue (valida todo lo demás); al llegar la toma se mete en el gancho con `video --tramo` + `final` + `verificar`, sin rehacer el video entero.

- ◐ 10-dic ~13:22: MASTER con Overgear sin huecos (de 10 negros a 2 de <0,5 s, transiciones); bandas 198/228 = Ventormenta y mapa original del juego (se quedan); congelado 1457 = pantalla final. −14,20 LUFS, candados OK. Falta: meter la toma Atlas at_gancho (21,9-35,1) con `fab.py wow_raros_20_50 video --rehacer 21-36` (ya va a rehacer_tramos.py) + fx/mezcla si trae sonidos + final + verificar; luego subir 12-dic 09:00 y monetizar.

- ◐ 10-dic ~14:15: apagón de la PC (~13:50-14:09). El MASTER de las 13:17 quedó ENTERO (1470 s, se lee hasta el final); lo único que murió fue el render 3D de at_gancho, que la sesión Atlas ya relanzó. Plan igual: toma lista → `fab.py wow_raros_20_50 video --rehacer 21-36` (va a rehacer_tramos.py) + final + verificar → subir 12-dic 09:00.

- ◐ 10-dic ~16:30: el usuario vio el MASTER: clips genéricos de zona donde debía salir el raro (p19 cocodrilo, p20 cangrejo) → regla §R69; 3 revisores proponen clip del raro por beat en scratchpad/propuesta_A/B/C.json; luego `bajar --rehacer` de los beats que cambian, `video` completo, `final`, `verificar`. Subida sáb 9:00 sigue en pie.
- ✔ (HECHO 10-dic ~19:00: pin en 66, 8 + voz p13 rehecha) 10-dic ~17:10 p13 Narillasanz: pin de Trabalomas MAL (50.2,59.2 = Costasur; era el 1.er punto de la lista de Wowhead Classic, 3 de 33 puntos sueltos en el pueblo). Wowhead Classic npc=2447: Alterac 353 puntos (toda la zona) + Trabalomas 33, de ellos 21 en el noreste junto al río (x 62-72, y 4-23; núcleo ~66, 8). CAMBIAR al re-render: efectos.py L312 → (66.0, 8.5, …, "66, 8 · noreste de Trabalomas, junto al río") y la frase p13_0 de la voz («cerca de cincuenta, cincuenta y nueve») → regenerar con la coordenada nueva y misma duración. Lección: pin = núcleo denso de los puntos, nunca coords[0].
- ✔ 10-dic ~21:00: MINIATURA = propuesta 4 (Humar, león negro, otra luz; él la eligió) → salida/miniatura.jpg y salida/miniatura_en.jpg (1920x1080, sin texto, sirve para EN); la anterior en salida/_miniaturas_viejas/miniatura_10dic_0945.jpg. La EN se sube a mano en Studio > Idiomas.

- ◐ 10-dic ~22:00: §R69 aplicado: 126 clips cambiados (busquedas.json; respaldo scratchpad), 163/169 pasan la revisión de hojas; 026 → Foreman Rigger; webcams ajenas recortadas (recorte_por 032 y 065-070). Raros SIN video (Mosh'gra, Trepazoso, Alma de Tanaris) = NUEVA animación `raro_grande` (modelo ×4 ESRGAN en caras/grandes/, contorno + glow + placa roja; probada: previews/raro_grande_prueba.jpg, no tapa nada). ⏳ re-render completo: fx --sin-montaje → mezcla → video → final → verificar (_rerender_r69.log).

- ◐ 11-dic ~09:10: MASTER re-render R69 listo (−14,20 LUFS, candados OK, CER 0,009). Detectores: franja 4:3 del mapa del juego en Jade (l0MDRdXgoAY 15-23,5 s) → 135/136/137/139 con desde 4,6/24,5/34,4/43,4; cocodrilo 022 con recorte_por 5,5 % lados. ⏳ rehacer_tramos 181,5-191,5 y 1147-1194 + final + verificar (_arreglo_franjas.log). Negros <0,5 s de Overgear y congelado de la pantalla final = aceptados.

- ✔ 11-dic ~09:45: SUBIDO https://youtu.be/3eZypEU_MiY · privado, programado sáb 12-dic 09:00 CDMX · miniaturas en-US/pt-BR/ar subidas en Studio (window.name desde localhost) · monetización Activada + mid-roll + cuestionario (Violencia 1.ª) → «Comprobando» · registrado en publicados y BITACORA.
- LECCIONES: §R69 (clip del raro, nunca de la zona); raro sin video → `raro_grande` (modelo ×4 ESRGAN + contorno); pin del mapa en el NÚCLEO denso de Wowhead, nunca coords[0]; `bajar -j 1` si ffmpeg da 3436169992; voz rehecha → atempo para conservar la duración y no mover beats; scripts propios con la carpeta del video PRIMERO en sys.path (si no, carga efectos.py de la raíz); longplays con mapa 4:3 en medio → cropdetect antes de fijar `desde`.

## Falta
- [ ] guion · voz · tiempo · beats/busquedas/bajar · medios y vetos · Atlas gancho · MG nuevas (≥ 3, R48) · efectos · audio · chequeo · MASTER · verificar · miniatura Flow · subir y programar 12-dic 09:00 · monetización

## Cierre (regla del 12-oct-2026)
- [ ] subido y PROGRAMADO, miniatura y registrado (`canales/cronicas_warcraft.json`, BITACORA)
- [ ] HALLAZGOS documentados

## Animaciones nuevas (§R48) — `nucleo/mg_botin.py`
- `ficha_raro`: medallón con ALAS de dragón (oro = raro, rojo = élite raro), insignia de nivel, cinta RARO/ÉLITE RARO y huella de domesticable.
- `bolsas`: 10 bolsas de botín que se llenan según la probabilidad («≈ 4 DE CADA 10» + muestra).
- `conjunto`: hoja de pergamino del conjunto con retrato de quien suelta cada pieza, sellos OPCIONAL y el bono (2) en verde.
- `reloj`: esfera de 24 h que barre la ventana de reaparición (12-18 h) con sello «+50 H SIN VERLO».
- `barra_lista`: barra 20→1 con rombos por tipo (oro/rojo) y huella en los domesticables.
