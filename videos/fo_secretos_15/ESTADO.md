# Los 15 SECRETOS de Fallout que se te pasaron — ESTADO
<!-- Máx. 60 líneas. Las 4 primeras viñetas las lee `python fab.py estado`. Actualízalo al terminar cada sesión. -->
- canal: radio_yermo · sáb 26-dic-2026 12:07 CDMX (2026-12-26T18:07:00Z; `fo_armas_nunca` salió el 23-dic a las 18:06:25Z → +72 h OK). Si no llega con calidad: 27-dic misma hora y anotarlo
- estilo: secuencia_yt + Kit Atlas Pip-Boy (24-25 % de tomas, 20 % de 3D A LA VISTA, al inicio; sesión Gavilán) → docs/estilo_secuencia_yt.md § Radio Yermo · docs/estilo_atlas3d.md
- etapa: voz ✔ · efectos ✔ · miniaturas ✔ → selección de voz en turno · Atlas en marcha · clips esperando a YouTube
- siguiente: `timeline.json` → avisar a Gavilán · `_busquedas.py` → `bajar` → hojas de medios

## Sesiones (plan de tramos · «continúa el video <alias>» retoma aquí · protocolo docs/sesiones.md)
- alias: «los secretos», «los 15 secretos de Fallout», «el de Yermo del 26»
- vista previa: no (directo al MASTER, §R03/§R79)
- leer al empezar: este ESTADO.md · `investigacion.md` · plantilla de código = `videos/fo_armas_nunca/`
| # | Tramo | Estado | Nota |
|---|---|---|---|
| 1 | investigación → guion → voz → Atlas → MASTER → subida | ✔ | sesión hija de Tlacuache, 24/25-dic · «continúa el video fo_secretos_15» |
| 2 | Atlas (Gavilán) ∥ clips + efectos + chequeo | pendiente | |
| 3 | mezcla → MASTER → verificar → subir 26-dic 18:07Z → monetización + idiomas | pendiente | |

## Decisiones sin el usuario
- 25-dic · T2 se acepta con dos menores: salto de 1 cuadro al agarrar el cañón (24.95 de la toma) y la tabla de la tumba asoma 0.35 s antes que el montículo (39.05).
- 25-dic · Cuestionario de anuncios: 1.ª opción en violencia (gameplay), desagradable con contexto, referencia a droga (la de Benny) y temas delicados (mención breve); resto «nada».
- 25-dic · N.º 15: la última nota del terminal la firma «Alexander House» (error del juego, fallout.wiki); se deja a la vista y se explica con un aviso.
- 25-dic · p7_4: tolerancia de cola .78 (la frase acaba hablando, completa).
- 24-dic 22:20 · ATLAS: con el timeline real el relieve a ras sumaba 133 s (13.3 %) y la regla U1 topa en 8 %. Se baja a ≤ 76 s: a ras solo el momento fuerte de cada toma, lo demás en el mapa plano con modelos. La cuota total (24 % / 23.5 % a la vista) no cambia.
- 24-dic · Duración 16 min 41 s (el encargo decía 14-16): no se recorta ningún secreto.
- 24-dic · 15 puestos mixtos (6 NV en p15-p10 para el Atlas, 4 FO3, 5 FO4); ninguno contado antes en fo_*/guion.py. Gancho = el tren que es una prenda de ropa (se resuelve en el n.º 1).
- 24-dic · El tren NO es un sombrero de un PNJ (mito): es pieza de BRAZO que lleva el jugador (PC Gamer). El guion desmiente el mito.
- 24-dic · Sin patrocinio (la voz no nombra marca). Una sola crítica con burla (Big D Angelo, AX90): no había más reales de ≤ 10 días.
- 24-dic · Suscripción con cifra real: 13 933 de 280 167 vistas (28 d) = 5 % → «solo cinco de cada cien».

- 24-dic · Atlas con subagente Opus en vez de sesión aparte: la app no dejó abrirla sola.
- 24-dic · Miniatura = el jugador con el metro puesto en el brazo, «ERES EL TREN».

## Lecciones (25-dic)
- La hermana de Red salía con HUD en RUSO en el clip bueno: mirar los rótulos del HUD en la hoja de clips, no solo la escena.
- `rehacer_tramos.py` partiendo del MASTER se frena por 1 cuadro si no hay pantalla final anexada y total·30 cae en ,5 o más: sacar antes `video_sin_audio.mp4` con `ffmpeg -map 0:v:0 -c copy` y volver a lanzarlo (reutiliza lo dibujado).
- `video_paralelo` borra los `tramo_*.mp4` al unir: después del MASTER, los arreglos van con `rehacer_tramos.py`.
- Mezcla: `fx.wav` está sin la ganancia final; medirlo contra la voz asusta sin motivo. Medir `final.wav`.
- Modelos de Bethesda con dos mallas del mismo nombre: `bethesda/nif.py` cruza las texturas (traje color piel). Arreglado solo en copia propia; el núcleo sigue igual.
- `_oir.py` (Whisper sobre la mezcla contra el guion, frase a frase) y `_tramos.py` (MASTER por adelantado con las tomas que ya están) sirven tal cual en otro video.

## En curso
- ✔ 25-dic 12:41 TERMINADO: https://youtu.be/40kHGUEowg0 programado sáb 26-dic 12:07 CDMX. Studio: anuncios + mid-roll + cuestionario («Adecuado»), miniaturas en/pt-BR/ar, pantalla final (Tamriel `lTF6lE1sUmU`, mejor opción, suscribirse). Opcional: miniaturas id/ru (`salida/miniatura_id.jpg`, `_ru.jpg`) cuando YouTube cree esos idiomas; pasar el A/B de título si se quiere (`titulos_alternativos`).
- ✔ 25-dic 12:29: SUBIDO y PROGRAMADO https://youtu.be/40kHGUEowg0 (sáb 26-dic 18:07 UTC). Falta en Studio: monetización + mid-roll + cuestionario, pantalla final y miniaturas por idioma; luego registro y commit.
- ✔ 25-dic 12:22: MASTER cerrado y `verificar` sin ERROR (30168 cuadros, desfase 0). SUBIENDO (log `_subida.log`): NO volver a lanzar `yt subir` sin mirar antes el log y Studio.
- ✔ 25-dic 12:06: `atlas/final/T2.mp4` hecha y mirada entera: LAS SEIS TOMAS LISTAS. Se quedan dos menores (salto de 1 cuadro al agarrar el cañón, 24.95; la tabla de la tumba asoma 0.35 s antes que el montículo, 39.05).
- ◐ 25-dic 11:58: en la fila, T2 final y detrás el cierre (`_master.log`): `_cierre.py` (seguro) → `chequeo` → `video_paralelo` (solo dibuja 116-164) → `final` → `verificar`. `_oir.txt`: 106 frases entendidas en la mezcla. Después: mirar T2 y MASTER completos → `yt subir … --publicar 2026-12-26T18:07:00Z` → Studio (mid-roll, idiomas) → registro → commit.
- ✔ 25-dic 11:55: REVISOR 5.ª ronda: revisión pre-render ✔ T2 (sobre `T2_f`; quedan menores sin arreglar: muñeca de Chance 26-27, fuego con base recta 24-33, cielo naranja plano). Gavilán forma el render final con caída más lenta y luz roja a la mitad. Tramo 308-360 hecho y mirado; mezcla hecha (−14 LUFS, voz 14-28 dB sobre efectos); promesas 60/60; `_oir.py` en turno. FALTA: `atlas/final/T2.mp4` → tramo 116-164 → `final` → `verificar` → subir.
- ✔ 25-dic 11:35: `atlas/final/T5.mp4` hecha y mirada entera; tramos 36-76, 241-293 y 630-700 hechos y mirados. En la fila 308-360. Solo falta T2 (hoja `T2_e` → revisor → render) y su tramo 116-164.
- ✔ 25-dic 11:19: `atlas/final/T1.mp4` hecha y mirada entera. En la fila: tramos 36-76, 241-293 y 630-700 (`_tramos.py`), T5 final y la hoja `T2_e`.
- ✔ 25-dic 11:08: 14 tramos del MASTER adelantados y mirados (1 cuadro cada 2 s). El 630-700 se borró para rehacerlo: el clip de saqueadores (scene-080) traía HUD en ruso; ya está recortado sin él. Faltan 36-76, 116-164, 241-293, 308-360 (tomas T1 T2 T4 T5) y 630-700.
- ✔ 25-dic 10:55: `atlas/final/T4.mp4` hecha y mirada entera. Listas T3 T4 T6; faltan T1 (`T1_d`), T5 (`T5_e`) y T2 (4 arreglos).
- ◐ 25-dic 10:50 REVISOR 4.ª ronda: T5 ✔ salvo 21-34 (se ve en `T5_e`); T2 ✗ (cuchillo sin sangre, Chance no se parece al cómic, Mensajero cava de espaldas, tumba presente en la pelea) → Gavilán.
- ◐ 25-dic 10:50 En turno `_tramos.py` (log `_tramos.log`): MASTER por adelantado, tramos 0-36 76-116 164-241 293-308 360-420 420-…-1005. Faltarán 36-76, 116-164, 241-293 y 308-360 (T1 T2 T4 T5). Al tenerlas: `video_paralelo.py fo_secretos_15 --n 4 --cortes 0,36,76,116,164,241,293,308,360,420,490,560,630,700,770,840,910,960` → `final` → `verificar`. Si se cambia `efectos.py` o un clip de un tramo hecho: borrar ese `salida/tramo_a_b.mp4`.
- ✔ 25-dic 10:36: `atlas/final/T6.mp4` definitiva y mirada entera. T4 formada para render final. Cuadros de T1, T5 y T2 en la fila → revisor 4.ª ronda.
- ◐ 25-dic REVISOR 3.ª ronda: T4 ✔ → a render; T1 ✗ (letrero H&H que parpadea 4.5-5.3 y antebrazo de Anthony 8.0/14.0). T6 renderizada, rehaciendo HUD (rótulos a los pies). T5 y T2 esperan últimos cuadros.
- ◐ 25-dic 10:12 REVISOR 2.ª ronda: T6 ✔ → a render; T5 ✗ solo por la piel clara de brazos/manos de Ulises (se corrige en copia del glb). Año inicial de T1 y T2 corregido a 2281. T1 y T4 con últimos cuadros en GPU; T2 completa en GPU → tercer revisor (T1 T2 T4 T5).
- ✔ 25-dic 09:57: `atlas/final/T3.mp4` hecha y mirada (hoja cada 0.5 s, sana). Gavilán corrigió T1 T2 T4 T5 T6 en el visor; faltan sus cuadros con GPU → revisor NUEVO → render. Sonidos `at_*` recopiados a `sfx/` (52 nombres, todos existen).
- ✔ 25-dic 09:55: `chequeo` previo LISTO sin ERROR (textos de los clips = solo del juego); scene-012 y 035 recortadas (planos quietos); 27 fotos con marcos y entradas que rotan.
- ◐ 25-dic 09:45 REVISOR APARTE (1.ª ronda): T3 ✔ → a render; T1 T4 T5 T6 ✗ (7 bloqueos: fajos-ladrillo T1; saqueador que no cae, víctima en la línea de tiro y manos/guitarra T4; molino sin aspas y tumba plana T5; botas y fusil T6). T2 aún en cuadros. Gavilán corrige y entrega por tomas sueltas → revisor NUEVO → render.
- ✔ 25-dic 09:35: VOZ (106/106, idioma OK), `timeline.json` 1005.6 s (T1-T6 sin mover), 117 clips cortados y mirados, música OST, sonidos del Atlas en `sfx/` y en `PISTAS`, promesas 1-3 y 21-60 miradas (4-20 caen en ventanas de toma 3D: mirar con `atlas/final`). Falta: Atlas (Gavilán repite T1 T2 T4 T5; T3 y T6 buenas) → revisor aparte → render → MASTER.
- ◐ 25-dic 09:20: la noche se fue en la fila (voz salió 09:10). p10_6 y p8_2 bien; p7_4 bien dicha pero con cola .74 (acaba hablando, transcripción completa) → tolerancia .78; `seleccionar`→`tiempo`→`beats`→`idioma_voz` en `_sel5.log`. Tanda única de cuadros Atlas (`atlas/_quinta.log`) empieza ahora.
- ⚑ FILA (aviso de «Buenos días», 24-dic noche): paso después de mezcla2 y montar2 del ermitaño y antes de wow_oro_1_30, con prioridad automática hasta el sáb 12:07; no tocar `prioridad.json` ni volver a formar lo mío. DISCO: mirar C: antes del MASTER; si baja de 15 GB, avisar a `local_d69ba2a7-aefb-4287-b9f8-5d0f2dec1524` ANTES de renderizar. Vie 25 mediodía: avisar si las tomas 3D no se están renderizando.
- ◐ 22:32 ATLAS: opción A hecha (3D grande 73.1 s = 7.3 %; cuota 24 % / 23.5 % a la vista). Tiempos finales: T1 36.5-75.2 · T2 117.1-163.1 · T3 172.1-194.3 · T4 242.1-292.9 · T5 308.9-359.2 · T6 387.2-418.0. Tanda única completa en la fila; las `T*_hud_*.jpg` anteriores son del diseño viejo, NO dárselas al revisor. `guion.MEZCLA = fx_bajo_voz (9, 140)` puesto (regla del canal) y `atlas/sonidos.py` corrido de nuevo: 50 sonidos.
- ✔ 22:10 TIEMPOS REALES: `timeline.json` 1000.6 s (16 min 41 s), 116 beats. `idioma_voz` marcó 3 frases → texto cambiado y 3 tomas nuevas de cada una (300 créditos): p10_6 (sin «Hoover»), p8_2 («Suena a cuento para niños, pero el señor Dashwood…»; ancla de `efectos.py` al día), p7_4 («con toda la razón del mundo»); en la fila `_sel4.log`. Todas van después de T6: no mueven el Atlas. Gavilán recalcula con el timeline. `_plan_clips.py` ajustado (192 planos, solo repetidos < 1.2 s). SIGUE al salir `_sel4`: `_plan_clips.py` → `_cortar.py` → `_cortar.py hoja` → `fx --seco` → música.
- ◐ ATLAS: Gavilán miró la 3.ª tanda y corrigió fuego T2/T6, arena y pintadas T3, velas T5, luz T6; 4.ª tanda en la fila. `chequeo` 0 ERROR, `repetidos` 0 ERROR, cuota 24.0 % (23.6 % a la vista) con tiempos provisionales. Núcleo: `atlas.js` + `alturaFina` y `yAbs` (aditivos, van en el commit de este video por trozos). Falta: ver fuego/arena/velas, sonidos contra la voz, revisor aparte.
- ⚑ 24-dic noche, FILA: la sesión «Novela wow» avisa que Edson pidió pasar primero a `novela_ermitano` (y alias ajolote_*), ~75 min de render más pruebas. No cancelar ni volver a formar nada mío. Con la entrega el sáb 12:07 aún cabe; si el Atlas aprobado no está renderizando el vie 25 a mediodía, avisar a la sesión madre y a «Novela wow» (`local_3e1d701b-a1ff-4da1-b8e3-e73a88f38d47`).
- ◐ 19:12 VOZ: tomas por idioma elegidas; `seleccionar` falló en 3 (y por entradas viejas de `eval.json`, ya limpias). Arreglado sin regrabar: p3_4 = s2 («Big D Angelo»; Whisper oye «Vic», mismo sonido), p4_5 texto = lo dicho («allá abajo»), p2_3 tolerancia de cola (CER 0). De nuevo en la fila → `_sel3.log`; éxito = `timeline.json`.
- ◐ 18:45 EN ESPERA DE GPU (detrás de er_sellen y ajolote): (1) voz `_sel2.log` → `timeline.json`+`beats.json`; (2) 3.ª tanda de cuadros Atlas `atlas/_tercera.log`. Las 9 hojas del plan ya están miradas (191 planos, 10 avisos menores). Ojo: por error quedó en la fila un `turno.py --help` (pid 46732): no usa GPU, falla solo en cuanto le toque y se borra; no se mató por la regla de no matar python. Al salir la voz: `_plan_clips.py` → `_cortar.py` → `_cortar.py hoja`.
- ✔ 18:50 YOUTUBE cedió 7 videos (18:15-18:23) y volvió a pedir «not a bot»: NO insistir. Ya en `_plan_clips.py` y con recorte en `_cortar.py` (ZOOM/TRAMO): H&H Tools `_mdvSD8pMPI`, Fens `cvKpgDQ-6bk`, iglesia `fakFWfaFkx0` (cámara del jugador recortada), cuervos `xmrShjp57rM`, Rockopolis+Argyle `R2CVHCSn2ik` (480p), Beantown+terminal de Tom `_Wi7ns5botw`. `QXuK2IS4uPs` descartado (trucos en consola). Hojas miradas; `_tira.py` = tiras de prueba con el recorte puesto.
- ◐ 17:55 VOZ: `seleccionar` ✔ 91/106 (798 s; video ≈ 16 min); 10 toleradas por nombres (CER/TAIL_POR_FRASE en guion.py), 15 regrabadas con 3 tomas (5 con texto retocado). En la fila: `_elige_idioma.py` → seleccionar → tiempo → beats → idioma_voz (`_sel2.log`). Clips: ver línea de abajo.
- ✔ CLIPS 17:55: banco de 133 clips de archive.org (`bodega/BANCO.md`) y plan por palabra `_plan_clips.py` (182 planos, todos mirados en `previews/plan_N.jpg`). Con `timeline.json`: `fab.py beats` → `python -X utf8 _plan_clips.py hoja` → `_cortar.py` → `_cortar.py hoja`. Si YouTube cede (prueba 18:15): alcantarilla de Fens, iglesia, cuervos, Dashwood, Rockopolis.
- ◐ 24-dic 16:08: `seleccionar` MATADO POR MEMORIA (quedaban 4,4 GB en el sistema; pasajero, luego 24 libres). Vuelto a formar 16:15 con reintento; registro `_sel.log`. El disco C: oscila 21-39 GB por el archivo de paginación, no por archivos.
- 24-dic 14:20 · voz: `seleccionar`+`idioma_voz`+`tiempo` en turno (`_sel.log`); al salir `timeline.json` → avisar a Gavilán.
- Atlas: subagente Gavilán (Opus) trabaja en `atlas/` (T1 p15 … T6 p10; `atlas/ESTADO_ATLAS.md`); entrega hojas → revisor aparte → ✔ → render en turno. Plazo vie 25 mediodía.
- CLIPS: YouTube volvió a pedir «not a bot» a las 15:05 → siguiente intento 18:15 con un solo id (sin rodeos). Mientras, un subagente Opus saca gameplay de Internet Archive (World of Longplays FO3 + Broken Steel 720p, NV y FO4 1080p) y tráilers oficiales de Steam → `bodega/ia_*.mp4` + `bodega/BANCO.md`. Luego `cortes.json` {beat: [archivo, segundo]} → `_cortar.py` → `_cortar.py hoja`.
- Tras `tiempo` y clips: `armar_musica_ost.py`, `_youtube.py`, `_promesas.py`, `fx --seco`, `fx hoja`.

## Hecho
- 24-dic: investigación (`investigacion.md`, `fuentes_wiki/`) · guion · `yt repetidos` OK · voz ElevenLabs cuenta 4: 2 754 créditos, saldo ≈ 41 789.
- 24-dic: `efectos.py` completo (0 anclas mal, hojas `previews/_hoja_fx_*.jpg` miradas) · pegatinas miradas · fórmula de Yermo al día.
- 24-dic: miniatura ES + en/pt/ar/id/ru en `salida/` (Flow, ingredientes sueltos; `prompt_miniatura.md`).

revisión pre-render ✔ T3 (revisor aparte, 2026-12-25 09:43, hojas `previews/_camara/T3_hud_1-2.jpg`)

revisión pre-render ✔ T6 (revisor aparte, 2.ª ronda, 2026-12-25 10:10, hojas `previews/_camara/T6_hud_1-2.jpg`)

revisión pre-render ✔ T4 (revisor aparte, 3.ª ronda, 2026-12-25 10:30, hojas `T4_hud_1-2.jpg` y `T4_b.jpg`)

revisión pre-render ✔ T1 (revisor aparte, 2026-12-25 10:45, hoja `T1_c.jpg`; retoques de 14.0/14.6/35.0 y menores se comprueban en `T1_d.jpg` antes de renderizar)

revisión pre-render ✔ T5 (revisor aparte, 2026-12-25 10:48, `T5_d.jpg`; 21-34 se comprueba en `T5_e.jpg` antes de renderizar)

## Animaciones nuevas (§R48) — `nucleo/mg_fo_secretos.py` + `mg_datos.py`
- `prenda` (inventario que descubre que el tren es ropa) · `cartas` (la correspondencia que se va torciendo) · `vigilancia` (cámara de seguridad) · `avistamientos` (mapa de sitios donde te espían) · `entregas` (hoja de reparto con sello).

## Lecciones de este video (solo lo no obvio)
- `turno.py` no tiene `--help` ni `--estado`: los toma como comandos y se forma en la fila.

## Cierre (regla del 12-oct-2026)
- [ ] subido y PROGRAMADO, miniatura ES + en/pt-BR/ar, monetización + mid-roll, registrado (`canales/radio_yermo.json`, BITACORA)
- [ ] HALLAZGOS documentados en manual/estilo

## Prueba A/B de miniatura (26-dic, §R86)
- ✔ En curso en Studio desde las 15:40 (comprobado al recargar): «ERES EL TREN» + «TIENE UN HIJO» + «ESTE FINAL EXISTE» (`miniatura_ing/atlas5/`). Fila en `docs/pruebas_ab_miniaturas.md`; primera lectura, 2-ene.
- ⚠ Mientras corre: NO cambiar la miniatura principal ni correr `yt aplicar`.
