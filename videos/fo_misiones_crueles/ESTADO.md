# Las 15 MISIONES más CRUELES de Fallout — ESTADO
<!-- Máx. 60 líneas. -->
- canal: radio_yermo · estreno sáb 2-ene-2027 12:05 CDMX (18:05Z)
- estilo: secuencia_yt (receta de Tamriel, Profeta con filtro de radio) + Kit Atlas Pip-Boy 20-30 % → docs/estilo_secuencia_yt.md, canales/formula/radio_yermo.md
- etapa: TERMINADO: subido y PROGRAMADO https://youtu.be/STUHvaBO0As (sáb 2-ene-2027 12:05 CDMX), 31-dic 14:23. Studio completo: 6 miniaturas de idioma, A/B armada, anuncios + mid-roll + cuestionario («Adecuado»: Violencia 1.ª, Desagradable 1.ª, Temas delicados 1.ª por Harold), pantalla final (Tamriel QHBtibHHAWU, mejor opción, suscribirse).
- siguiente: sáb 2-ene 12:22 ver que sea público y que la A/B diga «En curso»; proponer a Edson el comentario fijado (no publicarlo sin su sí). NO tocar la miniatura mientras corra la A/B.

- **31-dic 12:0x (Gavilán, correcciones del revisor hechas en las 6; 0 ERROR en chequeo, sonidos rehechos):** revisión pre-render ✔ T1 · ✔ T5 → `atlas/final/T5.mp4` y `atlas/final/T1.mp4` hechos y mirados (mudos: su sonido va en `atlas/tomas/T{1,5}_sfx.json`; el negro de 0,1 s en 12,03 de T1 es el corte a propósito Rey → plato). T2, T3, T4 y T6 esperan al revisor aparte (hojas `previews/_camara/T{2,3,4,6}_hud_*.jpg`; cuadros anteriores en `T*/_viejos`); con su ✔: `_final.py T2 T3 T4 T6` en turno.
  - T1 Rex ya está desde 15,3 · T2 ruta apagada, necrófagos y Jason con piel del juego (Jason con manos y brillo), lavabo de frente con pelo, aureola en Chris, llama, sin franja negra · T3 rastros apagados, campo con suelo (`capas_cr.js`: dos `suelo_cr` compartían programa), sin cable ni surcos, soldado en seco · T4 anillos apagados, perros fuera de llantas, cerebro visible (domo sin vidrio), sin disco · T5 cara del policía, manos de Ethel, cara de Walter (cabeza levantada en `sentado`; la cámara no baja de 26°), pareja entera · T6 flecha/rutas apagadas, niños .775/.70, luz del collar baja

## Sesiones
- alias: «el de Radio Yermo», «misiones crueles» · director: hilo de Tlacuache (la app no abre sesiones aparte mientras Edson va por Remote Control con recordatorios activos)
- leer al empezar: canales/formula/radio_yermo.md § 2026-12-28 y § 2026-12-19 (lecciones); canales/analisis/radio_yermo/2026-12-28.md; videos/fo_malvados_15/ESTADO.md

## Decisiones sin el usuario (§R79)
- 29-dic: Edson pidió «arranca también el de Radio Yermo». Tema = n.º 2 de la fórmula del 28-dic (investigación de ayer, no se repite el flujo).
- Fecha: MALVADOS se adelantó a hoy 15:45 → 72 h se cumplen vie 1-ene 15:45; se guarda la hora del canal: sáb 2-ene 12:05.
- Vetados: los 15 villanos de fo_malvados_15 como protagonistas, y lo ya contado en videos/fo_*.
- New Vegas primero (puestos 15-10): es el único instalado para el Atlas y ahí se carga el 3D. FO4 en los puestos altos.
- Duración final ~19 min (el plan era 14-17; malvados duró 18). n.º 1 = Avery: solo se tocó en una frase de fo_commonwealth_despues. Gancho = el perro Rey, cortado antes del daño.
- Ninguna frase manda ESCUCHAR nada (Edson, 29-dic, por el fallo de Fia).
- ElevenLabs: la cuenta 4 tenía 6 190 créditos el 29-dic y renueva el 16-ene; alcanza justo para este y wow_premios_ocultos.
- Plan inicial: 14-17 min · sin campaña · gancho = un caso concreto ya, sin explicar el formato · suscripción sin estadística, dentro de un comentario · cierre < 30 s · cada toma Atlas = un suceso.

## En curso
- **30-dic 17:3x:** ✅ las SEIS tomas Atlas escritas con sonido (T1-T6, 343 s, ≈ 244 s a la vista = 21,5 %; `atlas/ESTADO_ATLAS.md`), SIN ver en cuadros reales · ✅ `_promesas.py` (77 promesas, 0 FALTA, 9 escenas; falta mirar las hojas) · ✅ `_youtube.py` → `youtube.json` (6 idiomas, faltan miniaturas) · ✅ `_master.sh` · ninguna frase manda escuchar, no hace falta `_citas.py`. ◐ Falta máquina: `_cede.sh _r1.sh _q1.sh` espera a que VanCleef deje la fila vacía; luego `_r2 _r3 _r5` (14 personajes) → cuadros → REVISOR APARTE → renders.
- **30-dic 15:4x:** ✅ 132 clips cortados; revisor aparte: 106 pasan, 4 graves (p12_5 suite, p7_1 puerta, p1_0 y p1_3 con textos) y 22 leves → corregidos en `_plan_clips.py`/`_cortar.py`; ✅ recortados y mirados (`previews/clips_corregidos.jpg`). ◐ Gavilán pasa T1-T6 a los tiempos reales (sin tarjeta de video); sigue: cuadros de T1 → REVISOR APARTE → autorizar renders; mientras, `fx --seco`. Se quedan como están: p8_2 (un cuerpo en la cama y otro en el piso), p10_7 y el Pip-Boy de p4_2 (sin clip mejor); p4_6: el oso (`p4_oso`) entra justo en «osos»; p13_2: la foto `p13_violetta` no la puede tapar la toma 3D; p15: la secta sale 5 veces, Atlas o fotos tapan 2.
- **30-dic 12:0x:** ✅ VOZ 112/112, `timeline.json` (1 134,4 s) y `beats.json` (132) · ✅ idioma: 13 avisos, todos falsos (transcripción libre en español; nombres en inglés) · ✅ `_plan_clips.py` con tiempos reales (360 planos; quedan 4 avisos de planos de 0,7-0,9 s, aceptados) · ✅ anclas de efectos 0 fallos · ✅ `audio/musica.wav` (`armar_musica_ost.py`, OST oficial, orden nuevo). ◐ `_cortar.py` + hoja formados DETRÁS de VanCleef (`_cortar.log`). SIGUE: mirar `previews/clips_*.jpg` → Gavilán: pasar T1-T6 a los tiempos reales → `fx hoja` → promesas → mezcla.
- ★ **30-dic · Edson dijo «Si» a que Yermo pase UN RATO entre las escenas de VanCleef:** cubre terminar la voz (seleccionar, tiempo, beats, idioma). Los clips, Atlas y render siguen detrás de la novela.
- 30-dic: `seleccionar` dejó pasar 94 de 112; las otras 18 se cotejaron una por una: 13 solo por nombres o cifras y 5 por cola (CER 0, terminan en -60 dB o menos). Topes por frase en `guion.py`; no se regrabó nada. «Elijah» suena a la española, igual que en `fo_secretos_15`.
- ★ **29-dic 17:40 · Edson: «ya que termines lo de runa dale prioridad al canal de la novela… yermo puede continuar después de ese».** Orden de máquina: Runa → novela → Yermo. Sin paso en `prioridad.json`; todo lo pesado espera con `_espera_ram.py` (hueco libre + RAM). La salida del sáb 2-ene queda SIN prometer.
- **29-dic 17:15:** ✔ 6 animaciones nuevas miradas y corregidas · ✔ 100 fotos de fallout.wiki (`_pegatinas.py`, caras en `pegatinas/_caras.json`, hojas `previews/_todas_1-2.jpg` y `_caras.jpg` miradas) · ✔ 7 tarjetas de comentario · ✔ `efectos.py` + `mg_datos.py` escritos, anclas comprobadas (`_anclas.py`, 0 fallos). ◐ voz en revisión (`_sel.log`) · ◐ clips y Atlas en sus agentes. SIGUE: timeline → clips → «fx hoja» en turno → música → promesas.
- 29-dic 17:15: ✅ `misiones.md` (15 fichas + 7 reservas) · ✅ `guion.py` (2 604 palabras, ~19 min; intro + p15-p9 = New Vegas para el Atlas) · ✅ 7 comentarios, ninguno repetido · ✅ VOZ 110 frases en `voz/cands/` (3 112 créditos; quedan ~3 081 en la cuenta 4).
- 29-dic 17:40: ◐ `_sel.sh` en turno (seleccionar → tiempo → beats → idioma_voz; log `_sel.log`) · ◐ subagente clips (`_plan_clips.py`, `_clips_notas.md`) · ◐ subagente Gavilán (`atlas/ESTADO_ATLAS.md`; termina con la toma del gancho en cuadros) · director: animaciones nuevas `nucleo/mg_fo_misiones.py` y `efectos.py`.

## Hecho
- Carpeta creada.

## Falta
- [ ] misiones · [ ] guion · [ ] comentarios nuevos · [ ] voz · [ ] clips · [ ] Atlas (revisor §R78) · [ ] ≥ 3 animaciones nuevas · [ ] chequeo, MASTER, subida, Studio, miniaturas A/B e idiomas

## Animaciones nuevas (§R48; `nucleo/mg_fo_misiones.py`, datos en `mg_datos.py`)
`palanca` (p14: una sola palanca, cosecha o familia) · `etiqueta` (p13: 700 chapas → GRATIS) · `menu` (p12: la carta del Ultra-Luxe con los Gunderson) · `placa` (p5: la placa de Danse cae y sale la tuya) · `borrado` (p2: el plan del Instituto se borra solo) · `relicario` (p1: las dos Avery).

## Clips (29-dic, 19:50)
- ✔ Plan de clips: 112 frases, 360 planos, `bodega/` bajada (5,27 GB). Créditos y notas en `_clips_notas.md`. Nada cortado: espera `timeline.json` y `beats.json`.
- SIGUE, con los tiempos: `_plan_clips.py todo` → arreglar avisos nuevos → `_espera_ram.py 8` → `turno.py --yo fo_misiones_crueles "python videos/fo_misiones_crueles/_cortar.py"`.
- Decidido (§R79): cierre_1 = tarjeta/pantalla de Crónicas de Tamriel sobre el Oasis · p7_3 = tarjeta con el nombre de Martin Frobisher · p9 = tarjeta con `bodega/foto_frank_weathers.jpg` · intro_0 (Rey corriendo) y p10_3 (el cuarto diminuto) = toma 3D · el guion no necesita regrabarse.

- ✔ 31-dic 10:05 · MINIATURAS (12, Flow): principal «CONFÍA EN TI» (Rey y Gibson); A/B = A2 «SIGUE VIVO» (Harold) y A1 «SE VAN SIN ÉL» (Chris). en/pt/ar/id/ru en `salida/`. Hoja `previews/miniaturas.jpg`. Falta armar la A/B y subir las de idiomas en Studio.

- **31-dic 12:07 · revisión pre-render ✔ T2, T4, T6** (revisor aparte; T3 y T5 ya la tenían). Renders formados: `atlas/_f246.log`. Opcionales sin gastar vuelta: Chris agachado 45,3-47,1 (T2), luz verde de Rex 59-62 (T4), flecha gruesa 14,0 (T6). SIGUE: con los seis mp4 en `atlas/final/` → fx hoja → mezcla → chequeo → `_master.sh`.
