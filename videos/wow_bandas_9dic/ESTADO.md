# Las 3 BANDAS de WoW Forever (9-dic) — ESTADO
<!-- Máx. 60 líneas. Las 4 primeras viñetas las lee `python fab.py estado`. Actualízalo al terminar cada sesión. -->
- canal: cronicas_warcraft · **mié 9-dic-2026 09:00 CDMX (2026-12-09T15:00:00Z)** · Overgear campaña 3, integración 4: **http://overgear.s.gy/CRONICAS/9**, código CRONICAS10
- estilo: secuencia_yt + KIT ATLAS 3D (primera fusión: mapas 3D del mundo real cuando el guion lo pida, 2D cuando baste) → docs: docs/estilo_secuencia_yt.md · docs/estilo_atlas3d.md · copiar de `videos/wow_ajustes_macros/` y `videos/_kit_atlas3d/`
- etapa: guion (investigación de las bandas en curso)
- siguiente: guion.py con promesas visuales y Overgear tras el 1.er punto

## Sesiones (UNA sesión directo al MASTER, regla 5-nov)
- 2-dic: nace tras la prueba del kit Atlas 3D v4 (el usuario: «fusionándolo con el actual de Crónicas de Warcraft… con la promoción de Overgear… cuando se pueda o el guion lo amerite, metes el mapa 3D»). Tema recomendado por Claude con la investigación del 2-dic y aceptado por el usuario («hagamos tu recomendación»).
- 2-dic ~17:00: pausa por reinicio de la PC (cambio de disco). Retomar: «continúa el video el de las bandas» → leer el CHECKPOINT de «En curso».
- alias: «el de las bandas», «el del 9 de diciembre», «el de Overgear del 9-dic»
- leer al empezar: este ESTADO.md · `canales/formula/cronicas_warcraft.md` § FÓRMULA VIGENTE (2-dic) · docs/estilo_atlas3d.md · `videos/wow_ajustes_macros/ESTADO.md`

## Decisiones del episodio (2-dic-2026)
- Tema: las 3 BANDAS que abren el 9-dic (Barrow Deeps 10/8 jefes, Cumbre Hyjal 20/13, Guarida de Onyxia 40) con su MAPA 3D: dónde está cada una, cómo se llega, sintonización de Onyxia como RUTA por el mundo, corte de la guarida, cómo prepararse. El hotfix del 1-dic solo como dato (R49: el 9-dic tendrá 8 días).
- Duración ~25 min (24-27): nuestros mejores duran 24-30 min con ~40 % visto; más largo obligaría a rellenar (Blizzard esconde el botín).
- Miniatura: ONYXIA (ganó la A/B de errores 60 por 10,5 puntos); nada del orco tachado ni «ERRORES».
- Overgear entre el 1.er y el 2.º punto (min 4-5): coaching para tu primera banda; sin BiS, sin prometer botín, tamaños fijos 10/20/40, «WoW Forever» nunca «Classic», nada de Heroico/Mítico.
- Mapas: 2D original a todo color cuando baste; 3D (capa `mundo` con `marco` WorldMapArea) para la ruta de sintonización, la llegada a cada banda y el corte de la guarida.

## En curso
- ✅ 2-dic noche: efectos.py COMPLETO (subagente; 209 efectos, 37 rótulos, 4 SFX de Onyxia; animaciones nuevas: relevo, gema, reputacion, fases, sellos; 38 promesas en `previews/promesas_*.jpg`). Pausa de 4,7 s tras «muchas crías, encárguense» (o_fases partida: `o_fasesb`; respaldo `_guion_antes_pausa_crias.py`, `_resp_pausa/`) → beat scene-166 lleva el audio ORIGINAL «Many whelps! Handle it!» (lo baja el ayudante de clips). Video = 1737,5 s (28:57); 202 beats; capítulos corregidos. Pendiente: K7_cruce.mp4 roto (lo rehace la revisión 3D con la REGLA nueva del usuario: vista general = mapa de papel original, 3D solo la zona de la que se habla).
- ✅ 2-dic noche (ayudante 3): `efectos.py` COMPLETO (209 FX · 37 rótulos · 4 SFX · APOYOS con tooltips Wowhead): 13 tomas 3D a cuadro entero desde `atlas/tomas/_lista.json` (FX `video` → `atlas/render/<n>.mp4`; encima solo pegatinas pequeñas `pt()`), Overgear como wow_ajustes_macros (fondo de marca debajo, capturas `pantallas/og_coaching_*.jpg`), 10 comentarios, 4 mapas 2D fuera de las tomas, `_promesas.py` reescrito para este guion. Falta: render de tomas → `fx hoja` FAB_FX_FINAL (lo hace el usuario).
  Chequeos (19:40): `fx --seco` limpio · APOYOS generados (`apoyos/`, 6 tooltips Wowhead correctos) · `promesas.md` 38/38 «sí» + `previews/promesas_01-16.jpg` · variedad 77 pegatinas/27 entradas/0 repetidas · idioma OK · comentarios sin repetir. Avisos que quedan: densidad mapas 0,1/min y fichas 0,1/min (el chequeo no cuenta las 13 tomas 3D ni las 7 fichas-APOYO) · FALTA el audio real «muchas crías, encárguense» (23:33, R17 → clip) · `atlas/render/K7_cruce.mp4` ilegible («moov atom not found»: rehacer antes de la hoja) · OCR de clips (texto_clips) sin correr: tarda > 10 min · importar `efectos.py` tarda ~60 s (marcos oro del kit).
- ✅ 2-dic noche: VOZ CERRADA. 192 frases con toma (falsas alarmas de Whisper aceptadas en `CER_MAX_POR_FRASE`; reescritas: «¿sigues tú?», «el nueve de diciembre», «dos ojos de zafiro», «Y lo logramos»; FONETICA_APPLIO «Lady Prestor»→«Léidi Préstor»). idioma_voz OK; `_check_nombres` solo falsas alarmas. `tiempo` = **1732,5 s (28:52)**. Tramos de música partidos (todos ≤ 175 s; nuevos: Humedales, Tanaris, Tuercespina). Capítulos en youtube.json; bloque VOTA dice que hoy narran las tres por turnos. Respaldo `_guion_antes_cer.py`. Cuenta 3 de ElevenLabs en 0 → todo sale de la 4 (~48 270).
- ⏳ Kit Atlas 3D: el usuario reportó 4 fallas (armadura de Bolvar en el suelo, interiores visibles en edificios WMO, flechas muy básicas, mesa con utilería primitiva sin sombras → modelos del juego: libro, vela, tintero). Las arregla un subagente en `nucleo/atlas3d/` con hojas antes/después en `videos/_kit_atlas3d/render/arreglos_2dic/`. **Las 11 tomas 3D de este video se renderizan DESPUÉS de ese arreglo.**
- ⏳ 2-dic noche, 3 ayudantes en paralelo: (1) kit 3D (4 fallas) · (2) clips YT: `busquedas.json` → bajar → texto_clips → medios · (3) `efectos.py` completo (+ ≥ 2 animaciones nuevas en mg_wow). Ya hecho por mí: `mg_wow.relevo` (animación NUEVA: la voz que sale pasa la palabra, chispa dorada, la que entra estalla) + `fx_voces.py` (11 relevos + 2 papeletas `votacion`), `atlas/tomas.py` corrido (13 tomas, 404 s de 3D).
- SIGUIENTE: `atlas/tomas.py` → render de tomas (una a una) → clips fase 2 → efectos (placa de relevo + ≥ 3 animaciones nuevas) → fx --seco → promesas → chequeo → fx hoja → música → MASTER.
- ✅ 2-dic (tras reiniciar): `_turnos.py` aplicado → 41 escenas (6 partidas con id+«b», 11 `relevo_N`), NARRA por partes (E 8 308 · A 7 793 · P 7 386 caracteres), claves movidas en `_mapa_claves_turnos.json` (tomas.py ya remapeado, 21 refs), 53 tomas Applio-Jorge reusadas de `voz_applio_jorge/`. Respaldos: `_guion_antes_turnos.py`, `atlas/_tomas_antes_turnos.py`. ⏳ voz → seleccionar → idioma (`_voz.log`, `_sel.log`, `_idioma.log`).
- (hecho) CHECKPOINT 2-dic ~17:00 (el usuario reinicia la PC para cambiar de disco). AL VOLVER, EN ESTE ORDEN:
  1. **Pedido NUEVO del usuario (2-dic):** las 3 voces de la votación NARRAN EL VIDEO POR TURNOS, **4 partes iguales cada una**, e
     **INTERACTÚAN entre ellas en cada cambio** (escenas cortas `relevo_N` de 2-3 frases insertadas en cada corte: la que sale le
     pasa la palabra con un pique y la que entra contesta; personalidades: Remy Eleven = el nuevo, pulido, «pronunciación perfecta»;
     Remy Applio (Jorge) = el veterano del canal, nostálgico, se burla de Microsoft; el Profeta = grave, PLANO, se burla desde arriba).
     Además la placa de quién narra en cada relevo (NARRA/LEMAS ya en guion.py) y en `voces_5` decir que narran por turnos.
  2. Reparto calculado (por caracteres, ~1 690 c/u tras `voces`; parte 1 = intro+t_donde+t_lore = Remy Eleven, antes de `voces`).
     Rotación tras `voces`: A(Applio) P(Profeta) E(Eleven) A P E A P E A P → 4 partes cada voz:
       P2 A  t_jefes_0 → t_puerta_5        P3 P  t_puerta_6 → overgear_10     P4 E  h_donde_0 → h_lore_3
       P5 A  h_jefes_0 → h_rey_5           P6 P  h_rey_6 → o_alianza1_1       P7 E  o_alianza1_2 → o_alianza2_8
       P8 A  o_alianza2_9 → o_horda_6      P9 P  o_horda_7 → burla2_4         P10 E o_fases_0 → o_fases_13
       P11 A prep_0 → prep2_2              P12 P prep2_3 → cierre_9 (las 3 frases de voto del cierre siguen con su voz: cierre_4 Eleven, _5 Applio, _6 Profeta)
     Los cortes a media escena (t_puerta, h_rey, o_alianza1, o_alianza2, o_horda, prep2) = partir la escena en dos (id nuevo, p. ej. `t_puerta_b`) para meter `relevo_N` en medio.
     Revisar Overgear con la voz del Profeta (P3): FONETICA solo para Applio; brief §7 igual.
  3. Generar: `python fab.py wow_bandas_9dic voz` (Applio = gratis con Jorge; Profeta ≈ 1 400 créditos → sale de la cuenta 3 y luego la 4;
     Remy Eleven ya hecho, se regeneran solo las frases cuyo texto cambie). OJO: `voz/textos.json` solo detecta cambios de TEXTO: al
     cambiar la VOZ de una frase sin cambiar el texto, BORRAR a mano `voz/cands/<key>_s*.wav` (y su entrada de `voz/eval.json`).
     Tomas Applio-Jorge viejas en `voz_applio_jorge/cands/` (mismo texto sin corchetes) se pueden copiar para las frases que pasen a Applio.
  4. `seleccionar` → `python nucleo/idioma_voz.py wow_bandas_9dic` → `_check_nombres.py` (sobre las frases Applio) → `tiempo`.
  5. Luego: `atlas/tomas.py` (11 tomas 3D) → clips fase 2 (subagente A ya dejó `_candidatos.json`/`_fuentes_meta.json`) → efectos (placa de
     relevo + ≥ 3 animaciones nuevas) → música → MASTER → subir mié 9-dic 09:00 CDMX (`2026-12-09T15:00:00Z`).
  - Respaldo del guion antes de la votación: `_guion_antes_votacion.py`; antes de ElevenLabs: `_guion_applio_jorge.py`.
  - La selección que corría al reiniciar (Remy Eleven, 161 frases) se pierde: se repite en el paso 4 (eval.json en caché).
- ✅ 2-dic: VOZ = Remy Eleven tono original (el usuario). Clon también en la cuenta 4 (`85fXV7fDzTkc42RZ8wJT`). Escena `voces` tras t_lore (anuncio: Microsoft retiró la base de Applio → votación 1 Remy Eleven · 2 Remy Applio con Jorge · 3 el Profeta) + 3 frases de voto en el cierre (cierre_4-6); placa de quién narra en cada cambio (NARRA/LEMAS). Descripción con la votación. A los 7 días contar votos y decírselo al usuario.
- ✅ guion.py v2: 161 frases, 3 770 palabras (≈ 22 min + pausas 3D ≈ 24) con `_investigacion_wow_bandas_9dic_2.md` (correcciones: 5 fragmentos = Aullahelada/Hiladora/Zarpanudo/Pozo/Amethrax; legendario = Taldramir, primavera 2027, sin banda dicha; Rend en la SUPERIOR; 4 cráneos; Vermiothalak; Alianza 16 misiones, Horda 15). `yt repetidos` OK.
- ⏳ VOZ: Microsoft retiró la base fr-FR-Remy → regenerada con es-MX-JorgeNeural + RVC Remy (whisper es 0,99-1,0; `voz/eval.json` francés movido a `_eval_frances.json`, seleccionar repitiéndose). El usuario pidió probar ElevenLabs: `previews/voz_eleven_muestras.mp4` (Jorge+Remy · Remy Eleven cta 3 · Johnny), pregunta en la tele (`_tele_voz.log`). Remy Eleven entero ≈ 4 500 cr y solo la cuenta 3 lo tiene (~4 700); Johnny puede ir en la 4. Luego idioma_voz, _check_nombres, tiempo.
- ✅ Pegatinas (subagente B): 95 + 38 caras + `mapas/_puntos.json` (19 mapas); hojas `previews/pegatinas_check*.jpg`. Huecos: 21 jefes nuevos sin imagen real (solo 7 capturas de prensa), Vigías sin ícono.
- ✅ Mapas 3D: `_mapas.py` + `_relieve.py` + `_pins.json`. Tarjetas de 10 comentarios (`pegatinas/com_*.png`): lily_heen UgwKSJBlZ8yukqysGYZ4AaABAg · rubenaguilera2362 UgzvAkAcoZuhZnMZD194AaABAg · lordsolux Ugzhgj8jV-2Qu8Q93g54AaABAg · hectorjaviersolorzano1906 UgxEvKjJ4fRKU8FzB_t4AaABAg · ZonaInterditada Ugzztxz77TgBmCEPzuZ4AaABAg · Jornada_Casual UgyuuXtHHDTRsmXVz0V4AaABAg · bad.3lood Ugwbsv9gTlH63G9fUJ54AaABAg · cristianmuria8348 UgwAETJSs8gCyV3omTJ4AaABAg · VillStutz UgwnQogoIgEDlI8gJDl4AaABAg · JordiAmaya-y4i3h Ugz3bUg5MzpaJ3yf9AB4AaABAg (NO @elmilo071).
- ✅ Miniatura Flow (opción 0) → `salida/miniatura.jpg`; prompt en `prompt_miniatura.md`.

## Animaciones nuevas (R48, 2-dic) — nucleo/mg_wow.py
- `relevo` (fx_voces): la voz que sale pasa la palabra, chispa dorada en arco, la que entra estalla · 11 relevos (221-1597 s).
- `votacion` (fx_voces): papeleta con marco de WoW que enciende cada voz al pedir el voto · voces (178-214 s) y cierre (1686-1710 s).
- `gema`: 5 ranuras «?» se llenan con los fragmentos (hilo violeta al altar), se funden en espiral en la gema corrupta y viaja a los Vigías · t_puerta 292-316 s.
- `reputacion`: barra de reputación del juego partida por rangos (colores reales), el broche se FORJA con chispas, la estatuilla de búho cae y suelta «+», bandera en Honorable con «¿HONORABLE?» y sello · t_puerta 321-340 s y t_puertab 355-366 s.
- `fases`: barra de vida de Onyxia con muescas 65/40, cruce con destello, cartas de las 3 fases (pasadas ✔, activa con borde que late, retrato que flota en la fase aérea), habilidades una a una y sello · o_fases ×3 (1348-1364, 1374-1398, 1421-1440 s).
- `sellos`: pergamino que se desenrolla entre rodillos, sellos de lacre numerados estampados en serpentina con ruta de tinta, hitos con cara y sello «NUEVA» de oro · Alianza 16 (1076-1085 s) y Horda 15 (1113-1122 s).
- Del kit, con cambios: E.ficha_e (3 bandas, 4 roles, 4 cosas), M.calendario (apertura Asia/América), mapas del kit (mundo, Cuna del Invierno, Ventormenta, Inhóspitas).

## Hecho
- Investigación R45 del 2-dic en `canales/formula/cronicas_warcraft.md` § FÓRMULA VIGENTE (2-dic).

## Falta
- [ ] guion · voz · clips · mapas 3D (exportar casillas de Revolcafango, Hyjal…) · efectos · chequeo · render · final · verificar · miniatura Flow · subir y programar · monetización
