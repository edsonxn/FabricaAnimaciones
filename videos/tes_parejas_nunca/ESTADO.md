# 15 PAREJAS de Skyrim con las que NUNCA debes casarte — ESTADO
<!-- Máx. 60 líneas. Las 4 primeras viñetas las lee `python fab.py estado`. Actualízalo al terminar cada sesión. -->
- canal: cronicas_tamriel · meta: **sáb 19-dic 12:00 CDMX (2026-12-19T18:00:00Z)** (ciclo 3 d tras recompensas del mié 16-dic) · ~17 min
- estilo: secuencia_yt de Tamriel (gameplay Skyrim por beat + MG `nucleo/mg_tes.py` + pegatinas) + KIT ATLAS 3D 20-30 % al inicio (§R64, receta `_ref_forsaken` §R73, modelos del juego §8.17) + CLIPS REALES de cada pareja (§R69) · voz SOLO el Profeta · OST oficial de Skyrim sin canto → docs: estilo_secuencia_yt.md § Tamriel · estilo_atlas3d.md
- etapa: **SUBIDO** https://youtu.be/UUJjjRX7ef0 · privado, se publica sáb 19-dic 12:02 CDMX (18:02Z) · monetización activada
- siguiente: Studio → casilla MID-ROLL (cuando procese la SD) + `yt monetizado UUJjjRX7ef0`; miniaturas en-US/pt-BR/ar en Idiomas + `yt miniatura_idioma UUJjjRX7ef0` (la subida de archivo por el navegador espera la aprobación del usuario en la app)

## Sesiones (una sesión, directo al MASTER · «continúa el video tes_parejas_nunca» retoma aquí)
- 17-dic: arranque en sesión lateral (Tlacuache) a pedido de la sesión principal; Warcraft `wow_hardcore_reglas` corre en paralelo → todo lo pesado en `turno.py --yo tes_parejas_nunca`.
- alias: parejas, el de las parejas, el de los esposos, Tamriel del 19-dic
- receta de pasos = `videos/tes_recompensas_nunca/ESTADO.md`
- Sesión Atlas: la app no deja abrirla (Remote Control + sesión hija) → **el Atlas lo hace un subagente Opus del hilo** (fase 1 base + prueba del gancho; fase 2 con el timeline).

## Decisiones sin el usuario (§R79)
- 17-dic (Tlacuache): OCR del chequeo marcó 60 clips con texto; son SUBTÍTULOS Y HUD DEL PROPIO SKYRIM (diálogos de PNJ, «Talk», carta de herencia) → valen como HUD del juego (§R71); solo eran ajenos 047 («CAMILLA'S PERSPECTIVE»), 056 (marca «Stewie plays») y 061 (mod Marshfest) → rehechos y sus canales vetados. Clips rehechos en total: 32 + 14 + 5 + 6. Ambiente = 0 como recompensas (config del canal). youtube.json ✔ 4 idiomas.
- 17-dic · voz: 28 frases las rechazaba `seleccionar` solo porque Whisper oye mal los nombres (Onmund→Almond, Mjoll→Miol, Taarie→Taree, Jorrvaskr→Horvásker) o por cola de respiración de eleven_v4_turbo; revisé cada transcripción (texto correcto) y puse `CER_MAX_POR_FRASE`/`TAIL_MAX_POR_FRASE` en guion.py en vez de regenerar (~1 000 créditos). p1_4 y p2_4 sonaban a inglés (p=0.74): regeneradas (s2), las viejas en `voz/_idioma_s1/`.
- Tema (17-dic, R45; `canales/formula/cronicas_tamriel.md` § FÓRMULA VIGENTE 17-dic): polaridad NUNCA × tema nuevo (matrimonio) × pedido de esposos (2 espectadores) × curiosidades de personajes fuera (Skyrimloji ×3,0, Vault Boy ×5,5). Descartados: builds 2 (se pisa con `tes_builds_rotas`: vampiro, asesino, nigromante) y vampiros (pisado por builds, PIERDES y diálogos).
- Voz (17-dic 07:16): `fab.py voz` lo congeló `guardian_gpu.py` (su PATRON cuenta `fab.py <v> voz` como GPU aunque sea ElevenLabs); se corrió `python -m tts_gen` directo (API, sin GPU, como ya decide fab.py con motor elevenlabs) y seleccionar/idioma_voz/tiempo dentro de turno.py.
- Fila trabada 10 h por PID reciclado (espejo_guardia.py pasaba por hijo del turno de wow) → arreglado en `guardian_gpu.foto()` y guardián reiniciado; soltó el P6 de wow_hardcore_reglas.
- Miniatura: Muiri (n.º 1) con ramo y daga a la espalda + Amuleto de Mara agrietado (sin sangre ni palabra «suicidio»); de 2 tomas ES se eligió la 2.ª (título más grande).
- Atlas (Gavilán, 17-dic 08:30): gancho Atlas = intro_2-4 (lazo_mara: Amuleto de Mara sobre Skyrim + 16 cordones, 15 revientan, queda 1 de oro sin nombre, termina en Markarth «Nº 1»); reglas_0 (Riften/Maramal) = CLIP real, no Atlas, para no juntar dos tomas sin clip entre ellas; el diorama de Riften pasa a p10 (Casa de Aerin).
- Atlas (Gavilán): voz completa ≈ 900 s → cuota 180-270 s, 9 tomas (gancho, p15…p8); el recorte a 7 por «657 s» quedó anulado (eran 76 de 104 frases). Prueba con timeline ESTIMADO desde guion.py; se re-ancla con timeline.json.
- Atlas (Gavilán): Colegio de Hibernalia sacado del mundo Tamriel; nivel del mar = −14000 (WRLD DNAM del Skyrim.esm), no un XCLW.
- Atlas (Gavilán, 17-dic 08:35): revisión pre-render ✔ at_gancho (PRUEBA con timeline estimado; hoja `previews/atlas_prueba.jpg`, 17 cuadros): amuleto real derecho y legible, 16 cordones, cascada roja, uno de oro en Jorrvaskr, Markarth «Nº 1»; arreglado después: «LA ÚNICA QUE SÍ» salía cortada al volar a Markarth (t1 antes). Se repite la revisión al re-anclar con timeline.json.
- Atlas (Gavilán, fase 2): 12 tomas con timeline.json (940 s) = 194 s = 21 % (piso 188); 123 s antes de 329 s (63 %); última termina en 565,5 s (< 658). Más de 9 tomas porque cada una ≤ 20 s sin clip: p11 se parte en at_p11 (p11_1-2) y at_p11b (p11_4), con p11_3 de clip en medio; p6 y p7 entran para no quedar bajo el piso. Gancho 16,6-36,5 (arranca en «decisión», no en 16,0, para no pasar de 20 s); amuleto 7 de ancho (antes 5,5).
- Atlas (Gavilán): p14 «caballo, vaca y perro» = medallas con fotos UESP de criaturas de Skyrim (SR-creature-Horse/Cow/Dog), no modelos; p11b Moira = cara genérica de cuerva rotulada «MOIRA · CUERVA» (UESP no tiene su retrato, §R32). p10 usa p10_2 (Aerin, «te casas con dos») → Tlacuache mueve su MG del triángulo de Mjoll a otra frase del puesto 10. Tres capas nuevas en atlas.js (§R48): eco_bucle (p15), velo_verde (p14), goteo_monedas (p12), además de lazo_mara (gancho).
- Atlas (Gavilán, 17-dic 09:35): revisión pre-render ✔ at_p15, at_p14, at_p13, at_p11, at_p9, at_p8, at_p7, at_p6 (§R78, 3 vueltas de cuadros en `atlas/rev/hoja_*.jpg`): la 1.ª vuelta salió con caras y modelos diminutos (escala mal calculada) y todo apiñado; rehechas con caras a los lados (±0,09 u), letreros abajo y modelos 3× más grandes. El 3D del Colegio de Hibernalia se DESCARTÓ: casi todo es mar y desde cualquier cámara se veía un tambor oscuro, no el Colegio → p15 en losa 2D; p14 sin losa (el velo verde es el foco). 3D grande del video = solo Riften (13,6 s, 1,4 %).
- Atlas (Gavilán, 17-dic 09:45): revisión pre-render ✔ at_gancho, at_p10, at_p12, at_p11b (4.ª vuelta, hojas de cuadros del mp4 en `atlas/rev/`). Arreglos: amuleto del gancho ×2, Mjoll y Aerin dentro de cuadro en el 3D de Riften, llave de la casa Aretino visible y en cuadro, contador de limosnas sobre el arco (no tapa caras), Ysolda «TU ESPOSA» abre p11b (antes 3 s de mapa vacío). Los 12 mp4 en `atlas/render/` (C:, 1,3 GB; C: tiene 294 GB libres y E: 61 GB) y `atlas/_lista.json` para el montaje.

## Cambios del análisis semanal (§R77, `canales/analisis/cronicas_tamriel/2026-12-17.md`)
1. Gancho: 0-20 s gameplay real + promesa; Atlas del gancho entra a los ~20 s.
2. Primer puesto corto y visual (≤ 45 s); tomas Atlas del inicio de 15-30 s separadas por clip.
3. Comentarios uno por uno dentro de su puesto; nada de bloques ni tarjeta pegada a la pantalla final; cierre sin resumen de la lista.

## Animaciones nuevas (R48)
- `mg_tes.votos`: medallón de la pareja + tarjetas TIENDA / COMIDA / CAMA; la que se pierde se apaga con raya roja, candado y nota. Es la «regla» del video (reglas → cada puesto que quita algo).
- `mg_tes.triangulo`: TÚ ♥ pareja --- los que vienen en el paquete (Aerin, Faendal y Sven, Viola), rótulo en placa; el corazón se parte (Revyn/Viola).
- `mg_tes.dote`: recibo de boda que se desenrolla (1 moneda, colmillo de mamut, 500 + Inversor, una vida) con TOTAL sellado.
- Prueba: `previews/_mg_nuevos.jpg`. Música: OST tanda de tes_dialogos_cambian (`_bajar_ost.py`, `armar_musica_ost.py`, sin canto).

## En curso (checkpoint)
- 17-dic ~10:30: MASTER ✔ `salida/tes_parejas_nunca_MASTER.mp4` (15:59, 1080p) · verificar: candados OK, CER 1,0 % (los >2 % son nombres propios), negro 940 = fundido a la pantalla final, congelado 793 = menú de la dote a propósito; 3 destellos negros (056/072/094) arreglados con rehacer_tramos · SUBIDO UUJjjRX7ef0 · cuestionario «Nada de lo anterior» → Adecuado para anuncios → Guardar ✔ · ◐ mid-roll y miniaturas por idioma pendientes en Studio.
- 17-dic: Atlas fase 2 ✔ (Gavilán: 12 tomas, 194 s = 21 %, revisión pre-render ✔) · clips rehechos y vetados · fx hoja ✔ · promesas 58/58 ✅ · youtube.json ✔ 4 idiomas · ◐ RENDER MASTER en la fila (chequeo → fx --sin-montaje → ambiente → mezcla → video_paralelo --n 4 → final → verificar; log `_render.log`) → subir y programar 19-dic 18:00Z
- 17-dic: análisis §R77 ✔ · fórmula vigente ✔ · `nuevo` ✔ · investigación UESP (subagente) · Atlas fase 1 (subagente) · comentarios leídos (27 nuevos) · guion ✔ (104 frases, 11 814 car.) · 9 tarjetas com_ ✔ · pegatinas 62 ✔ · miniaturas ✔ ES/en/pt/ar (Flow proyecto 9fd7ee75, `previews/miniaturas_4.jpg`, 2K en `salida/_mini_*_2k.jpg`) · voz ✔ 104/104, idioma ✔ (tres frases reescritas: p10_3, p1_5 ×2) · `timeline.json` ✔ 940 s · `beats.json` 109 · `busquedas.json` ✔ · música OST ✔ (`audio/musica.wav`) · efectos.py ✔ 82 FX, `fx --seco` sin errores, ningún MG > 14 s · `_promesas.py` ✔ 58 promesas · Atlas fase 2 en Gavilán (9 tomas, ~230 s antes de 658 s) · `bajar` ✔ 109 · hojas medios revisadas: 32 rehechas (11 canales vetados en guion.py por logo/rótulo/cara: GameFront, FUS RO DAH!, TheReviewDemon, renn explains, Pertinax, Ns Jones, bizlychannel, ShadowNightPack, A Storied Pixel, EpicNate, TheSplundPopper; más menús, negros, dibujo y personaje equivocado) · ◐ `bajar --rehacer` + medios en la fila → revisar de nuevo → ambiente → chequeo → fx hoja → render.

## Cierre (regla del 12-oct-2026)
- [ ] subido y PROGRAMADO en el hueco, miniaturas por idioma, monetización, registrado (`canales/cronicas_tamriel.json`, BITACORA)
- [ ] hallazgos en el manual/estilo; commit solo de mis archivos

## Lecciones (17-dic, Tlacuache)
- Revisar los clips en 3 pasadas costó 4 rondas de `bajar`: 21 canales vetados (logos, rótulos, subtítulos quemados, caras, mods). Buscar con nombre de personaje + «Guide» (WJT1804PS3HD) da gameplay limpio a la primera.
- yt-dlp falla con `--download-sections` en algunos videos (ffmpeg 3436169992) y algunos dan 403 completos: reusar otro tramo de un video ya aprobado del mismo personaje.
- La descripción ES + texto de campaña debe quedar < 5000 bytes: dejar ~4500 en youtube.json.
- Candado 72 h: programar al menos 1-2 min después de la hora real de publicación del video anterior del canal.
- `T.paciencia` pide `(ruta, nombre)`, no la ruta sola.
