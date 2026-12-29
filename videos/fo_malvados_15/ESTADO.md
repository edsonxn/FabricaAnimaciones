# Los 15 personajes más MALVADOS de Fallout — ESTADO
<!-- Máx. 60 líneas. Las 4 primeras viñetas las lee `python fab.py estado`. -->
- canal: radio_yermo · mié 30-dic-2026 12:07 CDMX (2026-12-30T18:07:00Z); si no llega con calidad, jue 31-dic misma hora y anotarlo
- estilo: secuencia_yt + Kit Atlas Pip-Boy (≥ 20 % de 3D A LA VISTA, T1-T5 = p15-p11, New Vegas) → docs/estilo_secuencia_yt.md § Radio Yermo · docs/estilo_atlas3d.md
- etapa: TERMINADO: subido y PROGRAMADO https://youtu.be/gQnszQKHI5s (mié 30-dic 12:07 CDMX)
- siguiente: nada por hacer; tras salir, ver que el A/B diga «En curso» y anotar su resultado en docs/pruebas_ab_miniaturas.md

## Sesiones (protocolo docs/sesiones.md)
- alias: «los malvados», «los 15 malvados de Fallout», «el de Yermo del 30»
- vista previa: no (directo al MASTER) · leer al empezar: este ESTADO.md · `investigacion.md` · plantilla de código = `videos/fo_secretos_15/`
| # | Tramo | Estado | Nota |
|---|---|---|---|
| 1 | análisis semanal → tema → guion → voz → Atlas → MASTER → subida | ✔ | sesión hija de Tlacuache, 28-dic |

## Decisiones sin el usuario
- 28-dic · Tema elegido con datos (MALVADOS ×2,27 nuestro; ranking de personajes ×5,7 fuera): fórmula del 28-dic.
- 28-dic · Orden: NV p15-p11 (ahí va el Atlas), luego mezcla FO3/FO4/FO2/FO1; n.º 1 = el Maestro con su voz original (`p1b` lleva `pre` 14.5 s).
- 28-dic · Una sola crítica con burla (Georgie, Lanza de fuego). La otra real tenía un nombre vulgar: fuera.
- 28-dic · Suscripción sin estadística (la última perdió 7,2 pp/min).

## Animaciones nuevas (R48)
- `nucleo/mg_fo_malvados.py`: recibo, identidad, cerebro, lata, ventilacion, correos, voces (7)

## En curso
- ◐ 28-dic: guion escrito (109 frases), `yt repetidos` OK.
- ✔ 28-dic: VOZ 109/109 en `voz/cands/` (2 896 créditos; saldo cuenta 4 ≈ 20 894). En turno: `_sel.log` = seleccionar → tiempo → beats → idioma_voz.
- ◐ Gavilán (subagente Opus) dirige T1-T5 en `atlas/`. Clips: `_bodega.py` baja ~47 fuentes de YouTube (`_bodega.log`). Pegatinas bajadas (`_pegatinas.py`).
- ✔ 28-dic: 7 animaciones NUEVAS en `nucleo/mg_fo_malvados.py` (recibo, identidad, cerebro, lata, ventilacion, correos, voces) probadas (`previews/_prueba_mg.jpg`); `efectos.py` escrito (107 FX, anclas ✔). Falta `sfx/maestro.mp3` + medir MAESTRO, clips y tiempos.
- 28-dic 11:40: `seleccionar` murió por memoria (libre 3.6 GB; 90 procesos claude.exe suman ~17 GB): relanzado con FAB_WHISPER_INT8=1.
- 28-dic 13:00: voz elegida 94/109 a la primera; 13 falsas alarmas (nombres/cifras) con umbral en guion.py y 2 regrabadas (p10_5, p3_4; las viejas en `voz/_v1/`). `sfx/maestro.mp3` = Mast19 recortado a 17.3 s (MAESTRO en efectos.py; p1b pre 17.8). `_sel.log` en turno. ◐ Subagente Opus «Plan de clips por frase» escribe `_plan_clips.py`/`_cortar.py` (notas en `_clips_notas.md`).
- 13:10: ancla «Número quince#2» corregida; prompts de miniaturas (N, A1, A2, idiomas) en `prompt_miniatura.md`; ingredientes pedidos a Gavilán en `miniatura_ing/src/`.
- 13:15: `tiempo` falló porque eval.json guardaba la medición vieja de p10_5/p3_4 (mismo nombre): entradas borradas y relanzado. Gavilán: T1-T5 corregidas a ojo, cuadros reales en fila de turno; las hojas T1/T2_hud viejas NO van al revisor; ventanas de clip = `atlas/tomas/_ventanas.json`.
- 13:40: p10_5 OK; p3_4 reescrita «Tú lo convences…» y regrabada (la «s» no se oía; viejas en voz/_v1 y _v1b). Relanzado seleccionar→tiempo→beats→idioma_voz.
- 13:45: plan de clips LISTO (343 planos, 0 avisos con tiempos provisionales; notas y huecos en `_clips_notas.md`). Bajando 6 videos para p1b_0, p14_3, p12, p11_5 (`_bodega2.log`); luego AgzFESlmEDY (p9_5), xCjOuDI03jE (p14_5), 1_p2J-QWLp8 (p7). OJO: p14_1 no pasar de 122.95; mirar carne en p8_3/p8_5. Con timeline: `_plan_clips.py` → `_cortar.py` → hoja.
- 13:36: ingredientes de Gavilán revisados: 3 errores de IDENTIDAD (Lanius sin máscara, Jeannie con vestido azul, Boone con lentes claros) mandados a corregir en las tomas. Miniaturas: ingredientes con imágenes del juego en `miniatura_ing/sube/` → Flow.
- 13:48: MINIATURAS LISTAS en `salida/`: miniatura (ES), _en, _pt, _ar, _id, _ru, _ab_tribu, _ab_quien. Clips extra bajados: Catedral (duXcz_JJg-I, x3xLocKhi9w), Silver Rush (epOrYksZ8ao), Big Sal/Nero (cpIFjRJU73g), batalla (WdVIm0CpgDM), platillo (AgzFESlmEDY), Divisoria (xCjOuDI03jE); no bajaron vmYSlsowr9A ni 1_p2J-QWLp8.
- 14:00: clips flojos cambiados en `_plan_clips.py`/`_cortar.py` (0 avisos con tiempos provisionales). Falta: timeline → `_plan_clips.py` sin --prov → `_cortar.py` → hoja.
- 14:05: retratos de Gavilán mirados contra las fotos del juego: identidad ✔ los 12 (Jeannie, Boone, Alice, Cass, Curtis, Hsu, Crenshaw, Nero, Big Sal, Clanden, Lanius, César). Pendiente suyo: cristales opacos de los lentes de Jeannie.
- 14:20: VOZ 109/109, timeline 1084 s (18:04), beats, cortes.json. 15 avisos de idioma: comprobando con `_idioma_contexto.py` (en turno). Cortando clips (`_cortar.log`).
- 14:32: MÚSICA armada (`audio/musica.wav`, 1084 s); efectos sin errores en seco (108 FX, 19 sonidos; pipboy/terminal copiados). Gavilán recalculó ventanas con el timeline: 29 % de Atlas, 21.8 % a la vista, 0 ERROR. Falta: terminar corte de clips y repetirlo (cambiaron p14_3, p13_4, p11_5, p15_4), hoja, idioma, cuadros reales de Gavilán.
- ~14:36: hoja de los 126 clips mirada. Cambiados McCarran por fuera, Nero (es el que trae rifle y va sin sombrero), subtítulo de la puerta de Diamond City. Bajando (`_bodega4.log`) New Reno, finales de FO2 y Albóndiga para p7 (casi un minuto de cara de Myron) y p8_5.
- El director dio PRIORIDAD a fo_malvados_15 en la fila hasta mié 30-dic 12:07: formar solo lo necesario y AVISARLE (SendMessage a local_b2947d08…) si se termina antes, para quitarla.
- 14:42: idioma ✔ (15 falsas alarmas, `voz/idioma_revision.md`).
- ~14:42: clips FINALES (126 beats, 297 planos a la vista). p7 con New Reno, mina de Redding y el final real de Myron; Albóndiga en p8_5; Nero visible en p12_4. La firma de `_cortar.py` ya incluye el recorte (antes un cambio de ZOOM no volvía a cortar).
- ~14:45: clips cerrados y descripción con 44 canales en créditos. subs_1 = hongo de Megatón.
- 14:47: 1.ª hoja de efectos revisada: ~20 arreglos de lugar (caras tapadas, encimes, Quincy ilegible, Preston y Marsden sin cara). 2.ª hoja en turno (`_fxhoja.log`).
- 14:58: efectos ✔ en 2.ª hoja; últimos toques: veneno más rápido, aviso Ciencia 60 dentro de cuadro, barra roja de Collins fuera del clip. Falta: tomas de Gavilán → revisor → render.
- ~15:05: promesas 25-67 miradas ✔ (1-24 dependen de T1-T5). Animación nueva n.º 8: `sobreviven` (20 → 5 de Quincy).
- 15:27: Gavilán entregó T1 y T2 (cuadros reales); revisor Opus aparte lanzado para las dos. T3-T5 en turno, una por una.
- 15:32: revisor aparte: T1 ✗ y T2 ✗ (`atlas/_revision_T1T2.md`): giros en seco, matones disparando de espaldas, fuego en óvalos, Cass sin ojos. De vuelta con Gavilán.
- 15:52: T1 corregida → 2.ª vuelta del revisor. T2-T4 a falta de pocos cuadros, T5 en turno.
- 15:56: T1 2.ª vuelta: 7/7 puntos resueltos; queda la cara de Carla en 24.20 (luz de la puerta). Si los cuadros salen limpios → render sin otra ronda.
- 16:00: revisión pre-render ✔ T1 (revisor 7/7 + cuadros 24.16-53.50 mirados). Render final T1 en turno (`atlas/_final.log`). T2 en 2.ª vuelta del revisor.
- 16:04: T2 2.ª vuelta: 7/8 ✔; queda la estatua con placas blancas (outpost_sitio sin _vidrio.py). Si 41.00/46.00/48.40 salen limpios → render.
- 16:13: T5 al revisor (1.ª vuelta). T2, T4, T3 con cuadros de cierre en turno. T1 en fila de render.
- 16:18: T5 1.ª vuelta ✗: tribu encimada + (decisión mía) vestirla con ropa del juego en vez de calzoncillos; 6 menores. Lista enviada a Gavilán. Con cuadros limpios → render.
- 16:20: T1 RENDERIZADA (atlas/final/T1.mp4).
- 16:35: T1 FINAL ✔ con letreros corregidos (tapaban la cara de Jeannie). T2-T5 corregidas, esperan cuadros de cierre en turno.
- 16:50: T3 y T4 al revisor (1.ª vuelta, hojas _rev + _cierre). T2 a falta de 2 cuadros, T5 de 3.
- 16:50: revisión pre-render ✔ T2 (7/8 + cierre mirado). Render final T2 en turno. T5 la forma Gavilán si sus 3 cuadros salen limpios.
- 16:53: T2 renderizándose, T5 ✔ y formada (_cierre_t5.sh). T3 ✗ (bomba fuera del vagón) y T4 ✗ (peatón en el portón, Ultra-Luxe mal señalado): lista a Gavilán, con permiso de formar los finales si los cuadros salen limpios.
- 17:08: T2 RENDERIZADA.
- 17:38: T5 RENDERIZADA. Faltan T3 y T4 (cuadros en turno).

- 18:02: `chequeo` corrido: 0 repetidos, Atlas 29 % / 21.8 % a la vista ✔, candados ✔. Avisos de idioma = falsas alarmas ya comprobadas. T3 y T4 mirados en cuadro real tras los arreglos: limpios; Gavilán retoca bardas/tren/humo y forma los finales (`_cierre.sh T3 T4`).
- Decisión sin el usuario: «Trapped In Fallout» estaba vetado por rótulos en OTRO video; el de University Point (Kellogg) está limpio en los 14 tramos usados → fuera del veto en este guion.
- 18:06: cierre T3+T4 formado; detrás, _tras_atlas.sh (promesas → fx --sin-montaje → mezcla), solo si existen las 5 tomas.
- 19:01: LAS 5 TOMAS RENDERIZADAS (atlas/final/T1-T5).
- 19:02: 103 sonidos de las tomas copiados a sfx/.
- 19:06: promesas 1-67 miradas ✔, fx y mezcla ✔ (-14 LUFS). MASTER en turno: video_paralelo --n 3 → final → verificar (log _master.log). Reanudable.
- 19:33: MASTER RENDERIZADO (970 MB, 18:04, CER .005). Falta mirarlo entero, idiomas id/ru en youtube.json, citas_audio.mp3 → subir.
- 19:35: MASTER mirado entero. 1 defecto (letrero ajeno en 511 s, scene-060): clip cambiado; se rehace 508-518 y 'final'.
- 19:36: youtube.json con en, en-US, pt-BR, ar, id, ru. En turno: arreglo de 508-517 → final → verificar. Después: yt subir … --publicar 2026-12-30T18:07:00Z
- 19:42: MASTER FINAL ✔ (verificar ✔, candados ✔). Subiendo a radio_yermo programado 2026-12-30T18:07Z.
- 19:48: SUBIDO https://youtu.be/gQnszQKHI5s · privado, PROGRAMADO mié 30-dic 12:07. Falta Studio: anuncios, miniaturas por idioma, A/B, pantalla final.
- 19:50: Studio: anuncios + mid-roll + cuestionario «Adecuado» ✔ (recargado), 0 reclamaciones ✔. Siguen miniaturas por idioma, pantalla final, A/B.
- 19:52: Studio: 6 miniaturas por idioma ✔ (recargado).
- 19:55: ✔ Studio completo (anuncios + mid-roll, cuestionario, 0 reclamaciones, 6 miniaturas por idioma, pantalla final 17:47-18:04, A/B guardado) y registrado en canal, BITACORA y tabla A/B.
- Lección: el OCR del chequeo no ve un letrero ajeno de 0,1 s al final de un tramo: `TRpipZWeOrI` trae texto en 4-8, 17-43 y 59+ s. Mirar el ÚLTIMO cuadro de cada tramo, no solo el centro.
- 29-dic 15:45: PUBLICADO por Edson a mano (era mié 30-dic 12:07). Comprobado 15:46: público, anuncios «Activada», A/B de miniatura «En curso…».
