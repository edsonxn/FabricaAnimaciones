# 10 YEARS Hunting Minecraft's Most Famous Picture — ESTADO
<!-- Máx. 60 líneas. Las 4 primeras viñetas las lee `python fab.py estado`. Actualízalo al terminar cada sesión. -->
- canal: mapped_in_blocks · primer 8:00 CDMX que alcance (vie 25 o sáb 26-dic; el hueco del jue 24 no da por la espera del Ajolote)
- estilo: secuencia_yt + Kit Atlas VOXEL ≥ 50 % (§C22) → docs/estilo_atlas3d.md §11 (+ §11.5 del Ajolote cuando la entregue)
- etapa: ⚠ DISCO E: DESCONECTADO (23-dic 11:36) → voz generada en E: (sin comprobar); en pausa
- siguiente: cuando vuelva E: (aviso de Tlacuache): copiar mc_pack_seed a C:, comprobar `voz/cands` (93 tomas s1 + eval.json) SIN volver a pagarlas → turno: voz --seeds 2 --solo panorama_5 cierre_2 herobrine_6 → seleccionar → idioma_voz → tiempo

## Decisiones sin el usuario (§R79)
- 23-dic · TEMA: cacería de las SEMILLAS de las imágenes famosas (pack.png, panorama del título…). Motivo con datos: Far Lands = 13 vistas en 2 d vs Herobrine 460 el 1.er día (1 832 a 5 d, casi todo de sugeridos): el canal necesita un término con demanda probada fuera (Wifies «Searching For A World That Doesn't Exist» 33,7 M) + misterio/investigación. Fórmula vigente 23-dic en `canales/formula/mapped_in_blocks.md`.
- 23-dic · Duración 12-15 min (fórmula); Atlas ≥ 50 % en papel ahora, tomas cuando entregue el Ajolote (pedido del usuario vía Tlacuache).
- 23-dic · Animaciones 2D nuevas: el Ajolote está editando `nucleo/mg_mc.py` (añade `rotulo`, `cifra`, `escala`, `corte` al final) → las mías van en un módulo aparte (`nucleo/mg_mc_semillas.py`) y se pasan a mg_mc.py tras su entrega; nada parecido a sus piezas (tarjetas, letreros, transiciones) hasta entonces.
- Atlas (Gavilán): terreno REAL de la semilla en T1, T2, T4-T9, T12 (mitad de 2011) y T14 (colina), con generador propio de Beta (`atlas/betagen.py`, cuadrado contra pack.png). RECREADOS a mano por no estar replicado su generador: prado de Herobrine (T3, T11), escena de Skull on Fire (T3, T10), montañas 1.18 (T12), cueva de hielo 26.4 (T13), Trial Chamber (T15) y sabana de Bedrock (T14).
- El icono de T1 sale en gris porque así es el archivo real del juego; el color llega cuando detrás brota la colina.
- 23-dic · Clip 074 = Minecraft Story Mode (la voz lo nombra, §R69): aceptado. Clip 075 = 3 s del tráiler oficial «Deep Freeze» (Mojang, sin rótulos ajenos): aceptado.
- 23-dic · Clip 035: YouTube bloqueó la descarga («not a bot»), así que se armó con el tramo limpio del menú de Beta 1.8 Pre-release (5,0-9,6 s del clip CrazyCauly bZuaivvgi3Q) a media velocidad; el panorama gira despacio y no se nota.
- 23-dic · Doblaje ES: `idioma_voz` marcó 3 frases y las 3 son falsas alarmas a propósito: «The Wild Update» y «Leave blank for a random seed» son semillas literales en inglés (el punto del video) y «¡Un récord!» es español (p 0,78). La pista salió igual (memoria: falsas alarmas comprobadas no se le piden oír).
- 23-dic · Fecha: vie 25-dic 14:00 UTC (8:00 CDMX), ciclo de 3 días tras Far Lands (21-dic).

## Animaciones nuevas (R48, ≥ 3; en `nucleo/mg_mc_semillas.py`, se fusionan a mg_mc.py tras la entrega del Ajolote)
1. `busqueda`: barra de BOINC en bloques de esmeralda que recorre 2^48 semillas (revisadas + voluntarios); ALARMA «FOUND IN THE LAST 5%» + la semilla en oro.
2. `embudo`: filtros de la cacería en losas de bloques que se angostan (281,474,976,710,656 → 700,000 → 1).
3. `casilla`: «Create New World» con la casilla vacía; el texto gris se ilumina y se teclea: ES la semilla del 26.4.
4. `pasto`: cuadrícula de pasto con la flecha de su giro; se marcan bloques y sale la coordenada.
Prueba: `previews/mg_semillas_prueba.jpg` ✔ (se lee sobre fondo verde).

## Sesiones
- Tlacuache (`local_b2947d08…`) pidió el video el 23-dic; Ajolote (`local_34bbe53d…`) avisa cuando el kit esté; tomas → Gavilán (`mc-atlas`, `local_e71b0784…`) con toma de prueba y revisor aparte (§R78).
- Retomar: «continúa el video mc_pack_seed».

## En curso (checkpoint)
- ✔ 23-dic 19:20 · MASTER cerrado (740 s, 1,3 GB; 069 = Pale Garden de noche con Creaking, rehecho con `video --rehacer 588-595` + `final`) y SUBIDO: iIP1NYv44HU.
- ◐ 23-dic noche · MASTER en cadena (turno): ambiente → sfx → fx --sin-montaje → mezcla → video_paralelo → final → verificar → `doblaje_es/mezclar.py` (log `_master.log`). Las 15 tomas Atlas están (385 s = 52 %). Tras el chequeo se rehicieron 033/035/050/064/072/073 (canales vetados, subtítulos ajenos, mapa de terror, tarjeta de texto) y se recortan 033/035/064 al 5 % para quitar marcas de agua. Promesas: revisor aparte 35/37 → 064 y 069 arreglados/pendientes. **PENDIENTE: scene-069 (588,7-594,2 visibles) sigue con un menú de crafteo de noche y no con el Pale Garden**: YouTube deja bajar ~1 clip por hora. Tras el MASTER: `bajar 69 --rehacer --url https://www.youtube.com/watch?v=4fNB75oAo1g --desde 1452` → mirar 3 cuadros → `fab.py mc_pack_seed video --rehacer 588-595` en turno → `verificar`.
- ✔ 23-dic · CLIPS 86/86 revisados en 4 rondas (§R71). Vetados: los canales que EXPLICAN la cacería (SalC1/Minecraft@Home, AntVenom, TheAetherGamer, FixLab, Pawin Vechanon «I am Wynn», toBlue49…), más palabras como found/how the. Los clips que quedan bajo una toma Atlas no se rehicieron (no se ven). Los últimos, 079 y 086, salen del longplay de Beta PIAwjXmo0yM (se bajaron tras el bloqueo «not a bot»).
- ◐ 23-dic · DOBLAJE ES listo en `doblaje_es/`: 93 frases traducidas a la medida del hueco inglés, voz Alex en español (cuenta 4, 2 248 créditos), 2 acortadas (cuadro_2, vacia_0), 28 con atempo ≤ 1,12, 0 sin caber. FALTA la mezcla, que necesita `audio/fx.wav` del MASTER: tras `fx`, copiar `../audio/fx.wav` y `../audio/musica.wav` a `doblaje_es/audio/` y, en UN turno: `-m mezcla` en `doblaje_es/` (PYTHONPATH=nucleo), luego la comprobación de idioma de `mc_pack_seed/doblaje_es` y ffmpeg a `salida/pack_seed_audio_es.m4a` (AAC 100k), como en `mc_farlands/doblaje_es/mezcla.log`.
- ◐ 23-dic tarde · clips: `plan_frases.py` → `busquedas.json` (86 beats) → `bajar` + `medios` en turno (`_bajar.log`); luego `fx hoja` con FAB_SIN_ATLAS=1 (`_hoja.log`). Al terminar: MIRAR las hojas de medios (§R71: caras, texto, otro juego → `--rehacer`) y la de FX.
- El disco E: ya NO es problema: la sesión de recuperación copió todo a C: y lo comprobó (0 dañados); ya no hay junctions (`dir /AL` vacío).
- ✔ Atlas (Gavilán, 23-dic tarde): LAS 15 TOMAS renderizadas y entregadas en `atlas/render/T1-T15.mp4` (385,4 s = 52 % del video), cada una con su ✔ de revisor aparte y su mp4 comprobado (duración, negros, congelados). Ventanas en segundos del video en `atlas/tomas/_lista.json`. Rehacer una: corregir → `mundos.py`/`tomas.py Tn` → `cuadros.py` → `entrega.py Tn` por `turno.py`. Menores aceptados: T8 fondo morado bajo el agua; T13 aro fino de hielo a ras del mar.
  - revisión pre-render ✔ T1 (revisor aparte n.º 3, 2026-12-23, hojas `previews/atlas/T1_hoja1-4.jpg`; dos rondas ✗ antes: cascada en cubos sueltos y fin del mar a la derecha, arreglados)
  - revisión pre-render ✔ T6 (revisor aparte, 2026-12-23, hojas `previews/atlas/T6_hoja1-4.jpg`; menores opcionales)
  - revisión pre-render ✔ T4, T7, T8, T9, T11, T12, T15 (revisores aparte, 2026-12-23 tarde; solo menores).
  - frenadas en la primera mirada y corregidas (T2, T3, T5, T10, T13, T14): plancha bajo la isla, Herobrine tapado, columnas sueltas, cráneo y torre flotando un bloque, témpanos a medias, colina en cáscara.
  - revisión pre-render ✔ T2, T3, T5, T10, T14 (segunda mirada, 2026-12-23 ~15:55; solo menores).
  - revisión pre-render ✔ T13 (tercera mirada, 2026-12-23 ~16:00; el hueco del mar era hielo sumergido que salía después que el agua que reemplaza)
  - T1 renderizada y entregada (38,5 s de GPU para 18,7 s: caben las 15, sin recorte). Cada toma sale con `atlas/entrega.py Tn` por turno (exige su ✔, comprueba el mp4 y escribe `atlas/tomas/_lista.json`). T2-T5, T7-T15: con revisor aparte (23-dic, tarde).
  Rehacer: `python -X utf8 atlas/mundos.py <T>` (hornea) · `atlas/tomas.py <T>` (cámara y capas) · `atlas/revisa.py <T>`. T6 usa las fotos de `T6caras`, que van antes.

## Hecho
- 23-dic tarde: EFECTOS 2D en `efectos.py`: 51 MG anclados a la voz (toasts, títulos, F3, foros, líneas de tiempo, contadores, sellos) + las 4 nuevas de `mg_mc_semillas` + `S.f3_punto` (F3 con X/Y/Z reales del panorama 61/75/−69; `MC.f3` trae la Y fija) + tarjeta del comentario de @Redman-tn3pz (`com_UgzZN9DyokI9x2h_reR4AaABAg`, en herobrine_8, §R74) + bloque TOMAS con `FAB_SIN_ATLAS`; `fx --seco` 53 efectos, 0 avisos.
- 23-dic tarde: SONIDOS del juego en `sfx/` (los de Far Lands + cerdo, cueva, explosión y lluvia de los assets del kit); 18 pistas (agua y cerdo se OYEN cuando la voz los nombra, §R17).
- 23-dic tarde: MÚSICA de la biblioteca, 7 tramos (LYRIA partido en 7 porque dificil+panorama pasaba de 175 s): zelda_oot t1 · satoshi t1 · polybius t2 · christa_pike t2 · arana_escusado t2 · satoshi t3 · christa_pike 2 → `audio/musica.wav` 740 s. Nada de C418/Lena Raine.
- 23-dic: VOZ LISTA: 93/93 frases, Alex (cuenta 4), 694,6 s, idioma_voz OK, `tiempo` → timeline 740 s; `beats` 86; capítulos en youtube.json; Atlas en papel 15 tomas = 384,4 s = 52,0 % (`atlas_plan.md`). panorama_5 y herobrine_6 reescritas porque Whisper oía «Seat»/«Kay Minster founded» en las dos tomas; las viejas, en `voz/_v1/`.
- 23-dic: MINIATURAS en Flow (Nano Banana 3, proyecto fa2f4f40… del canal): colina pack.png + cascada + cerdo, Steve con mapa y lupa; EN «1 IN 281 / TRILLION» → `salida/miniatura.jpg`, ES «1 EN 281 / BILLONES» (misma imagen editada) → `salida/miniatura_es.jpg`; originales 2720×1530 `miniatura*_flow.jpg`. Bajadas desde Chrome con fetch + `recibe.py` (sin ventanas). Lista Atlas en papel: `atlas_plan.md` (14 tomas ≈ 414 s ≈ 57 %).
- 23-dic: métricas 90 d + API, fórmula vigente, `fab.py nuevo mc_pack_seed --yt`.

## Falta
- [x] clips (§R71), FX, promesas (revisor aparte 35/37 → arreglados), 15 tomas Atlas, chequeo, MASTER, verificar
- [x] SUBIDO y PROGRAMADO: https://youtu.be/iIP1NYv44HU (privado → público vie 25-dic 14:00 UTC); título/descr. ES + srt + miniatura EN
- [x] Studio 23-dic: pantalla final (12:00-12:20: vídeo Far Lands v6Upu2sHauc + Suscribirse) y tarjeta de vídeo a Far Lands en 11:50, guardadas y comprobadas
- [x] ✔ 24-dic: miniatura ES (`salida/miniatura_es.jpg`) y pista de audio ES (`salida/pack_seed_audio_es.m4a`, 740 s) SUBIDAS en Studio > Idiomas > Español, con los clics del usuario; comprobado tras recargar (audio «Procesando...»). YouTube ya había generado su doblaje automático en 20 idiomas, incluido «Español (Estados Unidos)»: con el sí de Edson («Sí, quítalo») el automático de es-US quedó en BORRADOR («Dejar de publicar», reversible); los otros 19 siguen publicados.
